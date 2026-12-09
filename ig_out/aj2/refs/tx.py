import glob,json,subprocess,os,traceback,wave
import numpy as np
for tag in ('r7','r8'):
    o='ig_out/aj2/refs/'+tag
    try:
        meta=glob.glob(f'/tmp/v/{tag}.info.json')
        if meta:
            d=json.load(open(meta[0]))
            open(o+'_meta.txt','w').write('autor: %s / %s\ndata: %s\nduracao: %s\ncurtidas: %s comentarios: %s\nlegenda:\n%s\n'%(d.get('uploader'),d.get('channel'),d.get('upload_date'),d.get('duration'),d.get('like_count'),d.get('comment_count'),d.get('description')))
        vids=[f for f in glob.glob(f'/tmp/v/{tag}.*') if f.endswith(('.mp4','.webm','.mkv'))]
        if not vids:
            print(tag,'sem video'); continue
        v=vids[0]
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',v,'-vn','-ac','1','-ar','16000','-c:a','pcm_s16le','/tmp/a.wav'])
        w=wave.open('/tmp/a.wav','rb')
        a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768.0
        from faster_whisper import WhisperModel
        m=WhisperModel('small',compute_type='int8')
        segs,_=m.transcribe(a,language='pt')
        with open(o+'_tx.txt','w') as f:
            for s in segs: f.write('[%6.1f] %s\n'%(s.start,s.text.strip()))
        print(tag,'ok')
    except Exception:
        traceback.print_exc()
