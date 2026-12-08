import json, subprocess, os, asyncio, edge_tts
os.makedirs("p3tmp/out/voz", exist_ok=True); os.makedirs("p3tmp/out/clips", exist_ok=True)
lines = json.load(open("p3tmp/lines.json"))
async def tts():
    for sid, txt in lines:
        for v,tag in [("pt-BR-ThalitaNeural","thalita")]:
            await edge_tts.Communicate(txt, v, rate="+25%").save(f"p3tmp/out/voz/{sid}_{tag}.mp3")
asyncio.run(tts())
Q = {
 "serafim": "Serafim Corrêa vice-governador Amazonas coletiva queimadas Pará",
 "hana": "Hana Ghassan governadora Pará discurso",
 "hana_chapeu": "Hana Ghassan chapéu agro evento",
 "dino": "Flávio Dino STF queimadas Amazônia decisão",
 "heli_ibama": "helicóptero Ibama combate incêndio florestal Amazônia",
 "brigadistas": "brigadistas Prevfogo incêndio Pará 2026",
 "fumaca_santarem": "fumaça Santarém queimadas 2026",
 "fumaca_manaus": "fumaça Manaus queimadas",
 "fogo_almeirim": "incêndio florestal Almeirim Pará",
 "bombeiros_am": "bombeiros Amazonas enviados Pará incêndios",
}
cookies = os.environ.get("YTC","")
args=[]
if cookies:
    open("ck.txt","w").write(cookies); args=["--cookies","ck.txt"]
log={}
for k,q in Q.items():
    cmd=["yt-dlp",*args,"--no-playlist","-f","bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720]","--merge-output-format","mp4",
         "--download-sections","*00:00:20-00:00:50","--force-keyframes-at-cuts","--print-to-file","%(title)s | %(channel)s | %(webpage_url)s",f"p3tmp/out/clips/{k}.txt",
         "-o",f"p3tmp/out/clips/{k}.%(ext)s",f"ytsearch1:{q}"]
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=300)
    log[k]=(r.returncode, r.stderr[-400:])
json.dump(log,open("p3tmp/out/log.json","w"),indent=1)
