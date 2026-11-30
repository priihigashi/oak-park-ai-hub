import asyncio, json, os, edge_tts
cfg = json.load(open("tmp_tts/narr.json"))
os.makedirs("tts_out", exist_ok=True)
async def one(k, text):
    c = edge_tts.Communicate(text, cfg["voice"], rate=cfg["rate"], boundary="WordBoundary")
    words = []
    with open(f"tts_out/{k}.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append([round(ch["offset"]/1e7, 3), round((ch["offset"]+ch["duration"])/1e7, 3), ch["text"]])
    json.dump(words, open(f"tts_out/{k}.json", "w"), ensure_ascii=False)
async def main():
    for k, t in cfg["blocks"].items():
        await one(k, t)
asyncio.run(main())
