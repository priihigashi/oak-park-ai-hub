import urllib.request,json
u=open("ig_out/ana12/url.txt").read().strip()
open("ig_out/ana12/voz_ana.mp3","wb").write(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=120).read())
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
segs,_=m.transcribe("ig_out/ana12/voz_ana.mp3",language="pt",word_timestamps=True,beam_size=1,vad_filter=False)
out=[]
for s in segs:
    for w in s.words: out.append({"w":w.word.strip(),"s":round(w.start,3),"e":round(w.end,3)})
json.dump(out,open("ig_out/ana12/whisper_words.json","w"),ensure_ascii=False)
print(len(out))
