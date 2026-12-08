import subprocess,os,glob,json
os.makedirs('ig_out/aj2/clips',exist_ok=True)
jobs=[
 ('coletiva_a','https://www.youtube.com/watch?v=BFTXzJ1JHgs',600,9),
 ('coletiva_b','https://www.youtube.com/watch?v=BFTXzJ1JHgs',1500,9),
 ('coletiva_c','https://www.youtube.com/watch?v=BFTXzJ1JHgs',2400,9),
 ('coletiva_d','https://www.youtube.com/watch?v=BFTXzJ1JHgs',3300,9),
 ('plen_camara','ytsearch1:plenário Câmara dos Deputados votação deputados',90,9),
 ('plen_senado','ytsearch1:plenário do Senado sessão votação senadores',90,9),
 ('rua','ytsearch1:manifestação Esplanada dos Ministérios Brasília multidão',60,9),
 ('banco','ytsearch1:agência bancária movimento clientes Brasil reportagem',40,9),
 ('inss','ytsearch1:fila INSS aposentados agência reportagem',40,9),
 ('obra','ytsearch1:obra posto de saúde prefeitura emenda parlamentar reportagem',40,9),
 ('celular','ytsearch1:pessoa usando celular redes sociais b-roll',10,9),
]
log=[]
for name,url,ss,d in jobs:
    try:
        out=f'ig_out/aj2/clips/{name}_raw.%(ext)s'
        r=subprocess.run(['yt-dlp','--no-playlist','-f','bv*[height<=720]+ba/b[height<=720]','--download-sections',f'*{ss}-{ss+d}','--force-keyframes-at-cuts','--print','after_move:%(title)s | %(channel)s | %(webpage_url)s','-o',out,url],capture_output=True,text=True,timeout=300)
        meta=r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:]
        raw=[f for f in glob.glob(f'ig_out/aj2/clips/{name}_raw.*')]
        if raw:
            subprocess.run(['ffmpeg','-loglevel','error','-y','-i',raw[0],'-an','-vf','scale=540:960:force_original_aspect_ratio=increase,crop=540:960,fps=24','-c:v','libx264','-crf','30','-preset','veryfast','-movflags','+faststart',f'ig_out/aj2/clips/{name}.mp4'])
            subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','3','-i',f'ig_out/aj2/clips/{name}.mp4','-frames:v','1','-vf','scale=200:-2',f'ig_out/aj2/clips/{name}.jpg'])
            for f in raw: os.remove(f)
        log.append(f'{name}: {meta}')
    except Exception as e:
        log.append(f'{name}: ERRO {e}')
open('ig_out/aj2/clips/log.txt','w').write('\n'.join(log))
