"""Terceira escuta: jeitos de dizer as falas que saíram tortas."""
import json, os, re, subprocess, asyncio
import numpy as np, edge_tts, voz_local
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); V = AQUI + '/out/v3'; os.makedirs(V, exist_ok=True); L = []
FONTE = open(AQUI + '/voz_local.py').read(); A = "som_[0][1] - .1)"; assert FONTE.count(A) == 1
mods = {}
for m in (.1, .2, .3):
    x = {'__name__': 'vl', '__file__': AQUI + '/voz_local.py'}; exec(compile(FONTE.replace(A, f"som_[0][1] - {m})"), 'vl', 'exec'), x); mods[m] = x
n = 0
for t in ('Mão!', 'Mão.', 'A mão!'):
    for m in mods:
        for tom in ('+0Hz', '+22Hz', '+48Hz'):
            f = f'd{n}.mp3'; n += 1; open(f'{V}/{f}', 'wb').write(mods[m]['fala'](['dora', '-10%', tom], t)[0]); L.append([f, f'dora margem {m} {tom}', t, 'pt'])
E3 = [('pt-BR-FranciscaNeural', r, p, t, 'pt') for t in ('Mão!', 'Mão? Ou pão?', 'Pão na mão!') for r, p in (('-10%', '+0Hz'), ('-8%', '+22Hz'), ('-8%', '+48Hz'))]
E3 += [('en-US-AnaNeural', r, p, t, 'en') for p in ('+0Hz', '-25Hz') for r in ('-6%', '-14%') for t in ('A hug.', 'A hug!', 'It’s a hug.', 'I’ll write hug on it!', 'I’ll write: hug! On it!', 'I’ll write the word hug!', 'Shhh! You’ll wake him up!', 'Shh! You’ll wake him up!', 'Shush! You’ll wake him up!', 'Bread! Oops. Shhh.', 'Bread! Oops! Shh!', 'Bread! Uh-oh. Shh!', 'Wait. He loves that word! Say it like me.')]
async def um(f, x): await edge_tts.Communicate(x[3].replace('’', "'"), x[0], rate=x[1], pitch=x[2]).save(f)
async def todos():
    s = asyncio.Semaphore(6)
    async def g(i, x):
        async with s: await um(f'{V}/e{i}.mp3', x)
    await asyncio.gather(*[g(i, x) for i, x in enumerate(E3)])
asyncio.run(todos()); L += [[f'e{i}.mp3', ' '.join(x[:3]), x[3], x[4]] for i, x in enumerate(E3)]
from faster_whisper import WhisperModel
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=2, num_workers=2)
def ouve(x):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{V}/{x[0]}', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); a = np.concatenate([np.zeros(8000, np.float32), a, np.zeros(8000, np.float32)])
    return x + [' '.join(s.text.strip() for s in M.transcribe(a, language=x[3], beam_size=1, condition_on_previous_text=False)[0])]
R = list(ThreadPoolExecutor(2).map(ouve, L)); json.dump(R, open(AQUI + '/out/v3.json', 'w'), ensure_ascii=False, indent=0)
for r in R: print(' | '.join(r))
