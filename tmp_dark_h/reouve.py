"""Segunda escuta, com transcritor grande, das falas em que o pequeno errou. E três jeitos de dizer as palavras curtas em português."""
import json, os, re, glob, subprocess, asyncio
import numpy as np, edge_tts, voz_local
from faster_whisper import WhisperModel
AQUI = os.path.dirname(os.path.abspath(__file__)); N = lambda s: re.sub(r"[^\w' ]", ' ', s.lower().replace('’', "'")).split()
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
def ouve(f, l):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); a = np.concatenate([np.zeros(8000, np.float32), a, np.zeros(8000, np.float32)])
    return ' '.join(s.text.strip() for s in M.transcribe(a, language=l, beam_size=5, condition_on_previous_text=False)[0])
R = {}
for f in sorted(glob.glob(AQUI + '/pedidos/*.json')):
    n = os.path.basename(f)[:-5]; O = json.load(open(f'{AQUI}/out/{n}/ouvido.json')); R[n] = []
    for k, v, t, l in json.load(open(f)):
        if N(O[k][0]) != N(O[k][1]): R[n].append([k, v[0], t, ouve(f'{AQUI}/out/{n}/{k}.mp3', l)])
V = AQUI + '/out/variantes'; os.makedirs(V, exist_ok=True); R['variantes'] = []
async def ms(v, t, f): await edge_tts.Communicate(t, v, rate='-12%').save(f)
for i, t in enumerate(['Mão.', 'Mão!', 'Pão.', 'Pão!', 'Pão na mão!', 'Pão na mão.', 'Mão? Ou pão?', 'Caixa!', 'Caixa.', 'Oi, gato! Oi, bola! Oi, sapato!']):
    for nome, v in [('dora70', ['dora', 0.7, 0]), ('dora80', ['dora', 0.8, 0]), ('dora90', ['dora', 0.9, 0]), ('francisca', None), ('antonio', None)]:
        g = f'{V}/{i}-{nome}.mp3'
        try:
            if v:
                b = json.load(open(sorted(glob.glob(AQUI + '/pedidos/telefone*.json'))[0])); m = next(x[1] for x in b if x[1][0] == 'dora'); open(g, 'wb').write(voz_local.fala([m[0], v[1], *m[2:]] if not isinstance(m[1], str) else [m[0], f'{round((v[1] - 1) * 100):+d}%', *m[2:]], t)[0])
            else: asyncio.run(ms({'francisca': 'pt-BR-FranciscaNeural', 'antonio': 'pt-BR-AntonioNeural'}[nome], t, g))
            R['variantes'].append([f'{i}-{nome}', t, ouve(g, 'pt')])
        except Exception as e: R['variantes'].append([f'{i}-{nome}', t, 'ERRO ' + str(e)[:120]])
json.dump(R, open(AQUI + '/out/reouvido.json', 'w'), ensure_ascii=False, indent=0); print(json.dumps(R, ensure_ascii=False, indent=0))
