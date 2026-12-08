import json, requests, os
os.makedirs("p3tmp/out/img", exist_ok=True)
Q={"dino":"Flávio Dino","hana":"Hana Ghassan","serafim":"Serafim Corrêa","heli_ibama":"Ibama helicóptero incêndio","brigadistas":"brigadistas Prevfogo incêndio","fumaca_santarem":"queimada Amazônia fumaça Pará","fumaca_manaus":"fumaça Manaus queimadas","fogo_almeirim":"incêndio florestal Amazônia","edlin":"Ed-Lin Anselmo"}
H={"User-Agent":"p3-desmat-media-fetch/1.0 (github actions)"}
log={}
for k,q in Q.items():
  try:
    r=requests.get("https://commons.wikimedia.org/w/api.php",params={"action":"query","format":"json","generator":"search","gsrnamespace":6,"gsrsearch":q+" filetype:bitmap","gsrlimit":5,"prop":"imageinfo","iiprop":"url|extmetadata","iiurlwidth":1280},headers=H,timeout=30).json()
  except Exception as e:
    log[k]=str(e);continue
  pages=sorted((r.get("query",{}).get("pages",{}) or {}).values(),key=lambda p:p.get("index",9))
  got=[]
  for i,p in enumerate(pages[:3]):
    ii=p["imageinfo"][0];u=ii.get("thumburl") or ii["url"]
    md=ii.get("extmetadata",{})
    b=requests.get(u,headers=H,timeout=60).content
    fn=f"p3tmp/out/img/{k}_{i}.jpg";open(fn,"wb").write(b)
    got.append({"file":fn,"title":p["title"],"author":md.get("Artist",{}).get("value","")[:200],"license":md.get("LicenseShortName",{}).get("value","")})
  log[k]=got
json.dump(log,open("p3tmp/out/img/log.json","w"),indent=1,ensure_ascii=False)
