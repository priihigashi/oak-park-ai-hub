"""Grava a voz gratis de cada trecho e transcreve para conferir. pedidos/*.json = [[[voz, ritmo, tom], texto, lingua], ...]"""
import asyncio, glob, hashlib, json, os, subprocess, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); import voz_local, edge_tts
S = AQUI + '/saida'; I = S + '/indice.json'; idx = json.load(open(I)) if os.path.exists(I) else {}
chave = lambda v, t: hashlib.sha1(json.dumps([list(v), t], ensure_ascii=False).encode()).hexdigest()[:12]
P = {chave(v, t): (v, t, l) for f in glob.glob(AQUI + '/pedidos/*.json') for v, t, l in json.load(open(f))}
async def ms(sem, k, v, t):
    async with sem:
        for n in range(5):
            try:
                W, A = [], bytearray()
                async for x in edge_tts.Communicate(t, v[0], rate=v[1], pitch=v[2], boundary='WordBoundary').stream():
                    if x['type'] == 'audio': A.extend(x['data'])
                    elif x['type'] == 'WordBoundary': W.append([x['offset'] / 1e7, x['duration'] / 1e7, x['text']])
                if W: open(f'{S}/{k}.mp3', 'wb').write(bytes(A)); idx[k] = {'voz': v, 'texto': t, 'lingua': l_[k], 'palavras': W}; return
            except Exception as e: print(k, repr(e)[:120])
            await asyncio.sleep(1 + n)
        print('SEM VOZ', k, t)
l_ = {k: x[2] for k, x in P.items()}; falta = {k: x for k, x in P.items() if k not in idx or not os.path.exists(f'{S}/{k}.mp3')}
async def vai():
    sem = asyncio.Semaphore(6); await asyncio.gather(*[ms(sem, k, v, t) for k, (v, t, l) in falta.items() if '-' in v[0]])
asyncio.run(vai())
for k, (v, t, l) in falta.items():
    if '-' in v[0]: continue
    m, w = voz_local.fala(v, t); open(f'{S}/{k}.mp3', 'wb').write(m); idx[k] = {'voz': v, 'texto': t, 'lingua': l, 'palavras': w}
json.dump(idx, open(I, 'w'), ensure_ascii=False, indent=0)
from faster_whisper import WhisperModel
M = WhisperModel('small', device='cpu', compute_type='int8')
for k in falta:
    if k not in idx: continue
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{S}/{k}.mp3', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); a = np.concatenate([np.zeros(4800, np.float32), a, np.zeros(4800, np.float32)])
    idx[k]['ouvido'] = ' '.join(x.text.strip() for x in M.transcribe(a, language=idx[k]['lingua'], condition_on_previous_text=False)[0])
json.dump(idx, open(I, 'w'), ensure_ascii=False, indent=0); print(len(falta), 'trechos')
