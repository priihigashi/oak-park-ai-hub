import json, subprocess, os, asyncio, edge_tts
os.makedirs("p3tmp/out/voz", exist_ok=True); os.makedirs("p3tmp/out/clips", exist_ok=True)
lines = json.load(open("p3tmp/lines.json"))
async def tts():
    for sid, txt in lines:
        for v,tag in [("pt-BR-ThalitaNeural","thalita")]:
            await edge_tts.Communicate(txt, v, rate="+32%").save(f"p3tmp/out/voz/{sid}_{tag}.mp3")
asyncio.run(tts())
