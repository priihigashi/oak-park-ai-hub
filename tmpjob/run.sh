set -x
mkdir -p out/frames
yt-dlp -o "out/reel.%(ext)s" --write-info-json "https://www.instagram.com/reel/DggUEnlBM5F/" || echo FAIL > out/fail.txt
f=$(ls out/reel.* 2>/dev/null | grep -v json | head -1)
[ -n "$f" ] || exit 0
ffmpeg -v error -y -i "$f" -vf "fps=1,scale=360:-1" out/frames/f%03d.jpg
ffmpeg -v error -y -i "$f" -vf "scale=-2:1280" -c:v libx264 -crf 23 -preset veryfast -c:a aac -b:a 128k out/R1_video.mp4
python - <<'P'
from faster_whisper import WhisperModel
import glob,json,os
j=glob.glob('out/*.info.json')
if j:
    d=json.load(open(j[0]))
    open('out/meta.txt','w').write(f"uploader: {d.get('uploader')} / {d.get('channel')}\nupload_date: {d.get('upload_date')} ts {d.get('timestamp')}\nduration: {d.get('duration')}\nlikes: {d.get('like_count')} comments: {d.get('comment_count')}\n\nCAPTION:\n{d.get('description')}\n")
    os.remove(j[0])
f=[x for x in glob.glob('out/reel.*') if not x.endswith('.json')][0]
m=WhisperModel('small',compute_type='int8')
segs,_=m.transcribe(f,language='en',word_timestamps=True)
segs=list(segs)
open('out/transcript.txt','w').write("\n".join(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}" for s in segs))
json.dump([{"s":round(w.start,2),"e":round(w.end,2),"w":w.word} for s in segs for w in s.words],open('out/words.json','w'))
P
rm -f out/reel.*
ls -la out
