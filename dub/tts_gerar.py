import asyncio, json, os, edge_tts
segs=json.load(open("dub/dub_segs.json"))
os.makedirs("dub/out",exist_ok=True)
async def one(i,s):
    c=edge_tts.Communicate(s["t"],s["v"],rate="+8%",boundary="WordBoundary")
    words=[];f=open(f"dub/out/s{i:02d}.mp3","wb")
    async for ch in c.stream():
        if ch["type"]=="audio": f.write(ch["data"])
        elif ch["type"]=="WordBoundary": words.append([ch["text"],ch["offset"]/1e7,(ch["offset"]+ch["duration"])/1e7])
    f.close(); json.dump(words,open(f"dub/out/s{i:02d}.json","w"),ensure_ascii=False)
async def main():
    for i,s in enumerate(segs):
        for k in range(3):
            try: await one(i,s); break
            except Exception as e: print(i,e); await asyncio.sleep(2)
asyncio.run(main())
