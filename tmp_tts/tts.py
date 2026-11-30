import asyncio, json, os, subprocess, edge_tts
cfg = json.load(open("tmp_tts/narr.json"))
os.makedirs("tts_out", exist_ok=True)
async def one(k, text):
    c = edge_tts.Communicate(text, cfg["voice"], rate=cfg["rate"])
    await c.save(f"tts_out/{k}.mp3")
async def main():
    for k, t in cfg["blocks"].items():
        for att in range(3):
            try:
                await asyncio.wait_for(one(k, t), 90); print("ok", k, flush=True); break
            except Exception as e:
                print("fail", k, att, repr(e), flush=True)
asyncio.run(main())
from faster_whisper import WhisperModel
m = WhisperModel("small", compute_type="int8")
for k in cfg["blocks"]:
    p = f"tts_out/{k}.mp3"
    if not os.path.exists(p) or os.path.getsize(p) < 1000: continue
    segs, _ = m.transcribe(p, language="pt", word_timestamps=True)
    ws = [[round(w.start,3), round(w.end,3), w.word.strip()] for s in segs for w in (s.words or [])]
    json.dump(ws, open(f"tts_out/{k}.json","w"), ensure_ascii=False)
