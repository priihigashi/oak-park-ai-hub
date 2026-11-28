import json, re, subprocess, unicodedata, difflib, copy, sys
D = '/home/claude/hub/stf_v17_2'
SA = ("Agora, as mais cotadas. Estela Aranha, ministra do TSE, o tribunal das eleições, que antes comandou a Secretaria de Direitos Digitais do governo. "
      "Edilene Lôbo, que foi a primeira mulher negra no TSE e advoga há mais de vinte anos. Maria Elizabeth Rocha, há dezenove anos no tribunal militar e a primeira mulher a presidir ele. "
      "E Verônica Sterman, que entrou no tribunal militar no ano passado, só a segunda mulher na história dele. E tinha mais uma nas listas de antes, a Regina Helena Costa, "
      "juíza há cerca de trinta e cinco anos, que já presidiu uma seção do STJ e ficou de fora dessa nova.")
SB = ("E tem mais nomes que os movimentos negros pedem, e a Edilene também está nessa lista. Vera Lúcia Araújo, que já foi ministra do TSE e advoga há mais de quarenta anos. "
      "Adriana Cruz, juíza federal há mais de vinte e cinco anos e a primeira mulher negra secretária-geral do CNJ. Lívia Vaz, promotora na Bahia há vinte e dois anos, "
      "reconhecida entre as cem pessoas negras mais influentes do mundo. E Flávia Martins, juíza em São Paulo e a primeira juíza-ouvidora do Supremo.")

def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', s)

def align(script, wh):
    toks = script.split(); a = [norm(t) for t in toks]; b = [norm(w['text']) for w in wh]
    out = [None] * len(toks)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): out[i1 + k] = (wh[j1 + k]['start'], wh[j1 + k]['end'])
        elif op == 'replace' and j2 > j1:
            s0, e0 = wh[j1]['start'], wh[j2 - 1]['end']; n = i2 - i1
            for k in range(n): out[i1 + k] = (s0 + (e0 - s0) * k / n, s0 + (e0 - s0) * (k + 1) / n)
    for i in range(len(out)):  # interpola buracos
        if out[i] is None:
            p = next((out[j][1] for j in range(i - 1, -1, -1) if out[j]), 0.0)
            q = next((out[j][0] for j in range(i + 1, len(out)) if out[j]), p + 0.3)
            out[i] = (p, max(p + 0.05, q))
    return [{'text': t, 'start': round(s, 3), 'end': round(e, 3)} for t, (s, e) in zip(toks, out)]

def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

src = open(f'{D}/m16.js').read(); window = {}
M = json.loads(src[src.index('=') + 1:].rstrip().rstrip(';'))
S, W = M['scenes'], M['words']
A0, A1 = S[3]['start'], S[3]['end']; B0, B1 = S[5]['start'], S[5]['end']
wA_old = [w for w in W if A0 - .01 <= w['start'] < A1 - .01]; wB_old = [w for w in W if B0 - .01 <= w['start'] < B1 - .01]
leadA, tailA = wA_old[0]['start'] - A0, A1 - wA_old[-1]['end']
leadB, tailB = wB_old[0]['start'] - B0, B1 - wB_old[-1]['end']

wA = align(SA, json.load(open(f'{D}/v19/novoA_words.json'))); wB = align(SB, json.load(open(f'{D}/v19/novoB_words.json')))
# recorte dos novos trechos: começa lead antes da 1ª palavra, termina tail depois da última
cutA = (max(0, wA[0]['start'] - leadA), wA[-1]['end'] + tailA); cutB = (max(0, wB[0]['start'] - leadB), wB[-1]['end'] + tailB)
LA, LB = cutA[1] - cutA[0], cutB[1] - cutB[0]
dA, dB = LA - (A1 - A0), LB - (B1 - B0)
print('novoA', round(LA, 3), 'delta', round(dA, 3), '| novoB', round(LB, 3), 'delta', round(dB, 3))

# áudio
sh = (f"ffmpeg -y -loglevel error -i {D}/a/voz_analu.mp3 -i {D}/v19/novoA_raw.mp3 -i {D}/v19/novoB_raw.mp3 -filter_complex \""
      f"[0]atrim=0:23.56,asetpts=N/SR/TB,aresample=44100,aformat=channel_layouts=mono[s0];"
      f"[1]atrim={cutA[0]}:{cutA[1]},asetpts=N/SR/TB,aresample=44100,aformat=channel_layouts=mono,afade=t=in:d=0.012,areverse,afade=t=in:d=0.03,areverse,asetpts=N/SR/TB,adelay=166,asetpts=N/SR/TB[na];"
      f"[0]atrim={A1}:{B0},asetpts=N/SR/TB,aresample=44100,aformat=channel_layouts=mono[s1];"
      f"[2]atrim={cutB[0]}:{cutB[1]},asetpts=N/SR/TB,aresample=44100,aformat=channel_layouts=mono,afade=t=in:d=0.012,areverse,afade=t=in:d=0.03,areverse,asetpts=N/SR/TB[nb];"
      f"[0]atrim={B1},asetpts=N/SR/TB,aresample=44100,aformat=channel_layouts=mono[s2];"
      f"[s0][na][s1][nb][s2]concat=n=5:v=0:a=1[o]\" -map [o] -c:a libmp3lame -b:a 128k {D}/a/voz_v19.mp3")
subprocess.run(sh, shell=True, check=True)

def shift_t(o, d):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('t', 't0', 't1', 'ate', 't_nota', 't_eles') and isinstance(v, (int, float)): o[k] = round(v + d, 3)
            else: shift_t(v, d)
    elif isinstance(o, list):
        for x in o: shift_t(x, d)

NW = [w for w in W if w['start'] < A0 - .01]
NW += [{**w, 'start': round(w['start'] - cutA[0] + A0, 3), 'end': round(w['end'] - cutA[0] + A0, 3)} for w in wA]
NW += [{**w, 'start': round(w['start'] + dA, 3), 'end': round(w['end'] + dA, 3)} for w in W if A1 - .01 <= w['start'] < B0 - .01]
bB = B0 + dA
NW += [{**w, 'start': round(w['start'] - cutB[0] + bB, 3), 'end': round(w['end'] - cutB[0] + bB, 3)} for w in wB]
NW += [{**w, 'start': round(w['start'] + dA + dB, 3), 'end': round(w['end'] + dA + dB, 3)} for w in W if w['start'] >= B1 - .01]

def tw(ws, *keys):  # tempo da 1ª palavra que bate com a sequência
    ks = [norm(k) for k in keys]
    for i in range(len(ws)):
        if [norm(w['text']) for w in ws[i:i + len(ks)]] == ks: return ws[i]['start']
    raise SystemExit('não achei ' + ' '.join(keys))

NS = copy.deepcopy(S)
for i, s in enumerate(NS):
    if i == 3: s['end'] = round(A0 + LA, 3)
    elif i in (4, 5): s['start'] = round(s['start'] + dA, 3); s['end'] = round(s['end'] + dA + (dB if i == 5 else 0), 3)
    elif i > 5: s['start'] = round(s['start'] + dA + dB, 3); s['end'] = round(s['end'] + dA + dB, 3)
    if i == 4: shift_t(s, dA)
    if i > 5: shift_t(s, dA + dB)
ws3 = [w for w in NW if NS[3]['start'] <= w['start'] < NS[3]['end']]
ws5 = [w for w in NW if NS[5]['start'] <= w['start'] < NS[5]['end']]

# cotadas: tempos novos + 2ª linha em cada número
c = NS[3]['campos']
tE, tEd, tMe, tV, tR = tw(ws3, 'Estela'), tw(ws3, 'Edilene'), tw(ws3, 'Maria', 'Elizabeth'), tw(ws3, 'E', 'Verônica'), tw(ws3, 'a', 'Regina')
for p, t in zip(c['tras'], [tE, tEd, tMe, tV, tR]): p['t'] = round(t, 3)
EXTRA = {'Estela Aranha': ('Antes: Secretaria de Direitos Digitais', tw(ws3, 'que', 'antes')),
         'Edilene Lôbo': ('Advoga há mais de 20 anos', tw(ws3, 'e', 'advoga')),
         'Maria Elizabeth Rocha': ('1ª mulher a presidir o STM', tw(ws3, 'e', 'a', 'primeira', 'mulher', 'a', 'presidir')),
         'Verônica Sterman': ('Só a 2ª mulher na história do STM', tw(ws3, 'só', 'a', 'segunda')),
         'Regina Helena Costa': ('Já presidiu seção do STJ · fora da lista de 27/11', tw(ws3, 'que', 'já', 'presidiu'))}
for q, t in zip(c['numeros'], [tE, tEd, tMe, tV, tw(ws3, 'juíza', 'há', 'cerca')]):
    q['t'] = round(t, 3); ex, te = EXTRA[q['quem']]; q['extra'] = ex; q['t_extra'] = round(te, 3)
c['passos'][0]['t'] = round(tw(ws3, 'o', 'tribunal', 'das', 'eleições,'), 3)
c['passos'][1]['t'] = round(tw(ws3, 'no', 'tribunal', 'militar', 'e'), 3)

# movimentos: rosa, Edilene primeiro com selo
c = NS[5]['campos']; NS[5]['pal'] = {'bg': '#FF53AB', 'ink': '#0D0E0C', 'ac': '#FFE27A', 'escuro': 0}; NS[5].pop('cor_tema', None)
NS[5]['source'] = 'Campanha Mulheres Negras Decidem; Correio Braziliense e Veja, 11/2026; AJUFE; CNJ; MPBA; STF; Folha. Lívia: lista MIPAD 2020. Vídeo: Câmara, 11/11'
c['rosa'] = True
c['aviso'] = {'texto': 'Não estão nas listas de cotadas, só a Edilene está nas duas', 't': round(NS[5]['start'] + 0.45, 3)}
c['itens'] = [
    {'nome': 'Edilene Lôbo', 'foto': 'a/edilene_fix.webp', 'fato': 'Também está na lista dos movimentos', 'chip': 'Ex-TSE', 'selo': 'Já citada · nos dois grupos', 't': round(tw(ws5, 'e', 'a', 'Edilene'), 3)},
    {'nome': 'Vera Lúcia Araújo', 'foto': 'img:vera', 'fato': 'Ex-ministra do TSE · advoga há mais de 40 anos', 'chip': 'Ex-TSE', 't': round(tw(ws5, 'Vera'), 3)},
    {'nome': 'Adriana Cruz', 'foto': 'a/adriana_fix.webp', 'fato': 'Juíza federal há mais de 25 anos · 1ª negra secretária-geral do CNJ', 'chip': 'Juíza federal', 't': round(tw(ws5, 'Adriana'), 3)},
    {'nome': 'Lívia Vaz', 'foto': 'a/livia_fix.webp', 'fato': 'Promotora há 22 anos · entre as 100 pessoas negras mais influentes (2020)', 'chip': 'Promotora MPBA', 't': round(tw(ws5, 'Lívia'), 3)},
    {'nome': 'Flávia Martins', 'foto': 'img:flavia', 'fato': 'Juíza em SP · 1ª juíza-ouvidora do STF', 'chip': 'Juíza TJSP', 't': round(tw(ws5, 'E', 'Flávia'), 3)}]
fv = c['faixa_video']; fv['t0'] = round(NS[5]['start'] + 0.044, 3); fv['t1'] = round(fv['t0'] + 13.026, 3)

# Flávia ✓ doutorado na tabela das negras
for r in NS[7]['campos']['linhas']:
    if r['rotulo'] == 'Doutorado em Direito': r['v'][5] = 'ok'

OUT = {'scenes': NS, 'words': NW, 'version': 19, 'audio': 'a/voz_v19.mp3',
       'vel': {'messias_fim': NS[2]['end'], 'opiniao': NS[8]['start'], 'cta': NS[9]['start']}}
open(f'{D}/a/m19.js', 'w').write('window.__M16=' + json.dumps(OUT, ensure_ascii=False) + ';')
print('audio', round(dur(f'{D}/a/voz_v19.mp3'), 3), 'fim', NS[-1]['end'])
for s in NS: print(s.get('title'), s['start'], s['end'])
print('protesto (som) novo início:', round(52.72 + dA, 3))
