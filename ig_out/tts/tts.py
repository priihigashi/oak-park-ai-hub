import asyncio,json,edge_tts
V={"A":"pt-BR-AntonioNeural","J":"en-US-AndrewMultilingualNeural"}
async def go():
  out={}
  for s in json.load(open("ig_out/tts/segs.json")):
    c=edge_tts.Communicate(s["t"],V[s["v"]],boundary="WordBoundary")
    w=[];f=open("ig_out/tts/"+s["id"]+".mp3","wb")
    async for ch in c.stream():
      if ch["type"]=="audio": f.write(ch["data"])
      elif ch["type"]=="WordBoundary": w.append([ch["offset"]/1e7,(ch["offset"]+ch["duration"])/1e7,ch["text"]])
    f.close(); out[s["id"]]=w
  json.dump(out,open("ig_out/tts/words.json","w"),ensure_ascii=False)
asyncio.run(go())
