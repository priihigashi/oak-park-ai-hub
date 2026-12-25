"""Grava falas de historinha infantil com voz grátis e escuta de volta. Entrada: pedidos/<peca>.json = [[chave, [voz, ritmo, tom], texto, lingua]]. Saída: out/<peca>/"""
import json, os, sys, asyncio, subprocess, glob
import numpy as np
import edge_tts, voz_local
AQUI = os.path.dirname(os.path.abspath(__file__))
async def ms(S, v, t):
    async with S:
        for n in range(5):
            try:
                W, A = [], bytearray()
                async for x in edge_tts.Communicate(t, v[0], rate=v[1], pitch=v[2], boundary='WordBoundary').stream():
                    if x['type'] == 'audio': A.extend(x['data'])
                    elif x['type'] == 'WordBoundary': W.append([x['offset'] / 1e7, x['duration'] / 1e7, x['text']])
                if W: return bytes(A), W
            except Exception as e: print('tenta de novo', v[0], t[:30], e)
            await asyncio.sleep(2 + 2 * n)
        raise Exception('sem voz: ' + t[:60])
async def todos(L): S = asyncio.Semaphore(5); return await asyncio.gather(*[ms(S, v, t) for _, v, t, _ in L])
from faster_whisper import WhisperModel
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
def ouve(f, l):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    return ' '.join(s.text.strip() for s in M.transcribe(a, language=l, beam_size=1, condition_on_previous_text=False)[0])
for f in sorted(glob.glob(AQUI + '/pedidos/*.json')):
    n = os.path.basename(f)[:-5]; o = f'{AQUI}/out/{n}'; os.makedirs(o, exist_ok=True); P = json.load(open(f)); T = json.load(open(o + '/tempos.json')) if os.path.exists(o + '/tempos.json') else {}; O = json.load(open(o + '/ouvido.json')) if os.path.exists(o + '/ouvido.json') else {}
    falta = [p for p in P if p[0] not in T]; mic = [p for p in falta if '-' in p[1][0]]
    for p, (a, w) in zip(mic, asyncio.run(todos(mic)) if mic else []): open(f'{o}/{p[0]}.mp3', 'wb').write(a); T[p[0]] = w
    for p in falta:
        if '-' in p[1][0]: continue
        a, w = voz_local.fala(p[1], p[2]); open(f'{o}/{p[0]}.mp3', 'wb').write(a); T[p[0]] = w
    for p in falta: O[p[0]] = [p[2], ouve(f'{o}/{p[0]}.mp3', p[3])]
    json.dump(T, open(o + '/tempos.json', 'w'), ensure_ascii=False); json.dump(O, open(o + '/ouvido.json', 'w'), ensure_ascii=False, indent=0); print(n, len(falta), 'novas de', len(P))
