import asyncio, json, edge_tts
text=open("ig_out/tts12/narr.txt").read()
async def main():
    c=edge_tts.Communicate(text,"pt-BR-ThalitaMultilingualNeural",boundary="WordBoundary")
    words=[];audio=b""
    async for ch in c.stream():
        if ch["type"]=="audio": audio+=ch["data"]
        elif ch["type"]=="WordBoundary": words.append({"w":ch["text"],"s":round(ch["offset"]/1e7,3),"d":round(ch["duration"]/1e7,3)})
    open("ig_out/tts12/voz.mp3","wb").write(audio)
    json.dump(words,open("ig_out/tts12/words.json","w"),ensure_ascii=False)
asyncio.run(main())
