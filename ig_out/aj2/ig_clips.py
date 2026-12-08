import subprocess,os,glob
os.makedirs('ig_out/aj2/clips',exist_ok=True)
jobs=[('primo','DgqloMyzfy4'),('camara_a','Dgq4hFIs9uK'),('camara_b','DgsU-s-Atvz'),('camara_c','DgqlApHgsfR'),('senado_a','Dgiqi7XBS15'),('senado_b','Dgp6oJ1FpKX'),('pcd','Dgr8mqVsJAW'),('cadunico','Dgm6XzQha_H'),('mds_mesa','DgsD7ertSE5')]
log=[]
for name,code in jobs:
    url=f'https://www.instagram.com/reel/{code}/'
    r=subprocess.run(['yt-dlp','--no-playlist','-o',f'ig_out/aj2/clips/{name}_raw.%(ext)s',url],capture_output=True,text=True)
    raw=glob.glob(f'ig_out/aj2/clips/{name}_raw.*')
    if raw:
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',raw[0],'-an','-t','40','-vf','scale=540:960:force_original_aspect_ratio=increase,crop=540:960,fps=24','-c:v','libx264','-crf','30','-preset','veryfast','-movflags','+faststart',f'ig_out/aj2/clips/{name}.mp4'])
        os.makedirs(f'ig_out/aj2/clips/{name}_f',exist_ok=True)
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'ig_out/aj2/clips/{name}.mp4','-vf','fps=1/4,scale=135:-2',f'ig_out/aj2/clips/{name}_f/%02d.jpg'])
        for f in raw: os.remove(f)
        log.append(f'{name}: ok {url}')
    else:
        log.append(f'{name}: FALHOU {url} {r.stderr[-200:]}')
open('ig_out/aj2/clips/log_ig3.txt','w').write('\n'.join(log))
