"""Voz grátis que roda aqui dentro: português do Brasil, sem conta, sem gasto e sem serviço de fora. Kokoro-82M, licença Apache 2.0 (pode usar em vídeo que ganha dinheiro).
Vozes: dora (feminina), alex e santa (masculinas). Em peca.json: ["dora", "-6%", "+40Hz"] = nome, ritmo, tom. Tom mais alto = criança. O canal.py voz chama isto sozinho."""
import os, sys, json, re, hashlib, subprocess
CASA = os.path.expanduser('~/.cache/canal-dark/kokoro'); VOZ = dict(dora='pf_dora', alex='pm_alex', santa='pm_santa'); BASE = dict(dora=172., alex=134., santa=142.)      # tom natural medido de cada uma, em Hz
DE = dict([('modelo.onnx', 'https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped/resolve/main/onnx/model.onnx')] + [(v + '.bin', f'https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/voices/{v}.bin') for v in VOZ.values()])
def eh(voz): return voz in VOZ
def chave(v, t): return hashlib.sha1(json.dumps([list(v), t], ensure_ascii=False).encode()).hexdigest()[:12]
_k = None
def motor():
    global _k
    if _k: return _k
    try: import kokoro_onnx
    except ImportError: subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'kokoro-onnx'], check=True, capture_output=True); import kokoro_onnx
    import numpy as np; os.makedirs(CASA, exist_ok=True); falta = [(a, u) for a, u in DE.items() if not os.path.exists(f'{CASA}/{a}')]
    P = [(a, subprocess.Popen(['curl', '-sfL', '--retry', '4', '--retry-delay', '6', '--retry-all-errors', '-o', f'{CASA}/{a}.x', u])) for a, u in falta]
    for a, p in P:
        if p.wait(): sys.exit(f'Não consegui baixar a voz local ({a}). Tente de novo em 5 minutos, ou use pt-BR-AntonioNeural.')
        os.rename(f'{CASA}/{a}.x', f'{CASA}/{a}')
    if not os.path.exists(CASA + '/vozes.npz'): np.savez(CASA + '/vozes.npz', **{v: np.fromfile(f'{CASA}/{v}.bin', np.float32).reshape(-1, 1, 256) for v in VOZ.values()})
    _k = kokoro_onnx.Kokoro(CASA + '/modelo.onnx', CASA + '/vozes.npz'); _k.has_timings = True; return _k
# O modelo aprendeu os sons juntos (ou = O, tch = ʧ, dj = ʤ). Sem esta troca, "acordou" e "dormiu" saem tortos. Tabela do misaki, a biblioteca oficial da voz.
JUNTA = [('a^ɪ', 'I'), ('a^ʊ', 'W'), ('d^z', 'ʣ'), ('d^ʒ', 'ʤ'), ('e^ɪ', 'A'), ('o^ʊ', 'O'), ('ə^ʊ', 'Q'), ('s^s', 'S'), ('t^s', 'ʦ'), ('t^ʃ', 'ʧ'), ('ɔ^ɪ', 'Y'), ('^', ''), ('-', '')]
_g = None
def sons(t):
    global _g
    if not _g: motor(); from phonemizer.backend import EspeakBackend; _g = EspeakBackend(language='pt-br', preserve_punctuation=True, with_stress=True, tie='^', language_switch='remove-flags')
    if re.search(r'\bsh+\b', t, re.I): return ' '.join('ʃːː' + (m[1] or '') if (m := re.match(r'sh+\b([.!?,]*)$', x.strip(), re.I)) else sons(x) for x in re.split(r'(\bsh+\b[.!?,]*)', t, flags=re.I) if x.strip())      # "Shhh" é som, não letra
    p = _g.phonemize([t.replace('…', '...')])[0].strip()
    for a, b in JUNTA: p = p.replace(a, b)
    return re.sub('ɾə(?=[ˈˌ]?[bcdfgklmnpstvzʃʒʤʧɡɲʎ])', 'ɾ', p)          # o leitor de sons escreve "dor-a-miu"; aqui volta a ser "dormiu"
def fala(v, t):
    """(mp3 igual ao da Microsoft: 24 kHz, 48 kbps, dá para emendar; [[início, duração, palavra]])"""
    import numpy as np; nome, ritmo, tom = v; vel = min(1.6, max(.6, 1 + float(ritmo.strip('%')) / 100)); curta = len(t.split()) < 7
    ap = sons('Olha só, minha gente, que coisa boa.'); a, sr, tm = motor().create_timed(f'{ap} {sons(t)} {ap}' if curta else sons(t), VOZ[nome], speed=vel, lang='pt-br', is_phonemes=True, sentence_pause=.4, clause_pause=.12); tm = [(x.phoneme, x.start, x.end) if hasattr(x, 'phoneme') else tuple(x)[:3] for x in tm]
    if curta:                                                             # palavra sozinha sai torta ("Água!" virava "Saiguas", "Acordou?" virava "Cordoso"): é dita entre duas frases de apoio, que são cortadas fora. Frase de apoio curta não resolve o "ou" do fim
        n = len(motor().tokenizer.known(ap)); tm = tm[n:-n]; som_ = [x for x in tm if re.match(r'\w', x[0])]; c, f = max(0, som_[0][1] - .1), som_[-1][2] + .16; a = a[int(c * sr):int(f * sr)].copy(); m = int(.02 * sr); a[:m] *= np.linspace(0, 1, m); m = int(.1 * sr); a[-m:] *= np.linspace(1, 0, m); tm = [(x, i - c, e - c) for x, i, e in tm]
    k = max(.7, min(1.8, 1 + float(tom.replace('Hz', '')) / BASE[nome])); a = np.concatenate([np.zeros(int(.06 * sr), np.float32), a, np.zeros(int(.12 * sr), np.float32)]).astype(np.float32); f = 'alimiter=limit=0.9' if abs(k - 1) < .02 else f'rubberband=pitch={k:.4f}:formant=shifted:pitchq=quality,alimiter=limit=0.9'
    m = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', f, '-ar', '24000', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '48k', '-reservoir', '0', '-write_xing', '0', '-id3v2_version', '0', '-f', 'mp3', '-'], input=a.tobytes(), capture_output=True, check=True).stdout
    G = [[]]                                                              # fonemas separados por espaço = palavras faladas
    for s, i, e in tm:
        if s.isspace(): G.append([])
        elif re.match(r'\w', s): G[-1].append((i, e))
    G = [(g[0][0], g[-1][1]) for g in G if g]; W = t.split(); W = [w for w in W if re.search(r'\w', w)]; d = .06 + .046
    if len(G) != len(W):                                                  # o leitor juntou ou separou palavras: divide o tempo pelo tamanho de cada uma
        i, e = (G[0][0], G[-1][1]) if G else (0, len(a) / sr); n = [len(w) + 1.5 for w in W]; s = sum(n); c = [sum(n[:j]) / s for j in range(len(n) + 1)]; G = [(i + (e - i) * c[j], i + (e - i) * c[j + 1]) for j in range(len(W))]
    return m, [[round(i + d, 3), round(max(.04, e - i), 3), w] for (i, e), w in zip(G, W)]
def grava(d, pedidos, tudo=False):
    """Grava em PASTA/voz/local/ cada trecho que usa voz local. Só refaz o que mudou."""
    s = d + '/voz/local'; os.makedirs(s, exist_ok=True); T = json.load(open(s + '/tempos.json')) if os.path.exists(s + '/tempos.json') else {}; quer = {chave(v, t): (v, t) for v, t in pedidos if eh(v[0])}
    for c, (v, t) in quer.items():
        if not tudo and c in T and os.path.exists(f'{s}/{c}.mp3'): continue
        m, w = fala(v, t); open(f'{s}/{c}.mp3', 'wb').write(m); T[c] = w
    for x in os.listdir(s):
        if x.endswith('.mp3') and x[:-4] not in quer: os.remove(f'{s}/{x}')
    json.dump({c: T[c] for c in quer}, open(s + '/tempos.json', 'w'), ensure_ascii=False); return len(quer)
if __name__ == '__main__':                                                # teste: python3 voz_local.py dora "Oi, tudo bem?" saida.mp3 [ritmo] [tom]
    m, w = fala((sys.argv[1], *(sys.argv[4:6] + ['+0%', '+0Hz'][len(sys.argv[4:6]):])), sys.argv[2]); open(sys.argv[3], 'wb').write(m); print(w)
