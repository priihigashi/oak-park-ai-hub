import os,glob,json,subprocess,sys,math
from PIL import Image,ImageDraw
V=[l.split() for l in open('tmp_dark/lista.txt') if l.strip()]
os.makedirs('lote_out',exist_ok=True); os.makedirs('/tmp/v',exist_ok=True)
from faster_whisper import WhisperModel
M=WhisperModel('small',compute_type='int8'); R=[]
for tag,u in V:
    if tag.startswith('perfil_'):
        r=subprocess.run(['yt-dlp','--flat-playlist','--playlist-end','90','-J',u],capture_output=True,text=True)
        try: d=json.loads(r.stdout); E=[dict(id=e.get('id'),t=(e.get('title') or '')[:110],v=e.get('view_count'),d=e.get('duration'),ts=e.get('timestamp')) for e in d.get('entries',[])]; json.dump(E,open(f'lote_out/{tag}.json','w'),ensure_ascii=False,indent=0); R.append([tag,len(E),'ok'])
        except Exception as e: R.append([tag,0,(r.stderr or str(e))[-300:]])
        continue
    r=subprocess.run(['yt-dlp','-f','b[height<=720]/bv*[height<=720]+ba/b','--write-info-json','-o',f'/tmp/v/{tag}.%(ext)s',u],capture_output=True,text=True)
    vs=[f for f in glob.glob(f'/tmp/v/{tag}.*') if not f.endswith('.json')]
    if not vs: R.append([tag,0,r.stderr[-300:]]); continue
    v=vs[0]; m=json.load(open(f'/tmp/v/{tag}.info.json')); json.dump({k:m.get(k) for k in ('id','title','uploader','upload_date','duration','view_count','like_count','comment_count','channel_follower_count','webpage_url','description','channel','uploader_id','timestamp')},open(f'lote_out/{tag}.json','w'),ensure_ascii=False,indent=1)
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout or 30)
    try:
        import numpy as np; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32); S,i=M.transcribe(a,word_timestamps=False,condition_on_previous_text=False); open(f'lote_out/{tag}.txt','w').write(f'{i.language}\n'+'\n'.join(f'[{s.start:.1f}-{s.end:.1f}] {s.text.strip()}' for s in S))
    except Exception as e: open(f'lote_out/{tag}.txt','w').write('sem transcricao: '+str(e))
    c=[dict(t=(x.get('text') or '')[:200],l=x.get('like_count')) for x in (m.get('comments') or [])[:40]]
    if c: json.dump(c,open(f'lote_out/{tag}_comentarios.json','w'),ensure_ascii=False,indent=0)
    if tag.startswith('R'): subprocess.run(['ffmpeg','-loglevel','error','-y','-i',v,'-vf','scale=-2:960','-c:v','libx264','-crf','28','-preset','veryfast','-c:a','aac','-b:a','80k','-movflags','+faststart',f'lote_out/{tag}_video.mp4'])
    n=48 if tag.startswith('R') else 24; fs=[]
    for k in range(n):
        t=0.05 if k==0 else dur*k/n; f=f'/tmp/v/{tag}_{k:02d}.jpg'; subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',f'{t:.2f}','-i',v,'-frames:v','1','-vf','scale=200:-2',f])
        if os.path.exists(f): fs.append((t,f))
    if fs:
        I=[(t,Image.open(f)) for t,f in fs]; w,h=I[0][1].size; S=Image.new('RGB',(8*w,math.ceil(len(I)/8)*(h+14)),'white'); d=ImageDraw.Draw(S)
        for k,(t,im) in enumerate(I): x,y=(k%8)*w,(k//8)*(h+14); S.paste(im,(x,y+14)); d.text((x+3,y+1),f'{t:.1f}s',fill='black')
        S.save(f'lote_out/{tag}.jpg',quality=82)
    R.append([tag,round(dur,1),'ok'])
json.dump(R,open('lote_out/_resumo.json','w'),ensure_ascii=False,indent=0); print(R)
