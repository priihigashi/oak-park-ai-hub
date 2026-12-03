import asyncio, json, urllib.request, urllib.parse, os
from playwright.async_api import async_playwright
O="ig_out/assets12/img2/"; os.makedirs(O,exist_ok=True)
H={"User-Agent":"ReelAssetFetcher/1.0 (github.com/priihigashi)"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
for q,n in [("Palácio do Congresso Nacional Brasília","congresso"),("Congresso Nacional Brasil noite","congresso_noite")]:
    try:
        api="https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=8&gsrsearch="+urllib.parse.quote(q)+"&prop=imageinfo&iiprop=url|extmetadata|size&iiurlwidth=1600"
        d=json.loads(get(api)); pages=sorted(d["query"]["pages"].values(),key=lambda p:p.get("index",0))
        k=0
        for p in pages:
            ii=p["imageinfo"][0]
            if ii.get("width",0)<1200 or not ii["url"].lower().endswith((".jpg",".jpeg")): continue
            k+=1; fn=f"{n}_{k}.jpg"; open(O+fn,"wb").write(get(ii["thumburl"]))
            md=ii.get("extmetadata",{}); open(O+fn+".txt","w").write(json.dumps({"title":p["title"],"artist":md.get("Artist",{}).get("value",""),"license":md.get("LicenseShortName",{}).get("value",""),"url":ii["descriptionurl"]},ensure_ascii=False))
            print("ok",fn,p["title"])
            if k>=4: break
    except Exception as e: print("FAIL",q,e)
P={
"cade_whatsapp_head.png":"https://www.gov.br/cade/pt-br/assuntos/noticias/cade-abre-inquerito-contra-meta-e-aplica-medida-preventiva-suspendendo-novos-termos-do-whatsapp-sobre-ia",
"cade_apple_head.png":"https://www.gov.br/cade/pt-br/assuntos/noticias/cade-forma-maioria-pela-homologacao-de-tcc-em-investigacao-sobre-praticas-da-apple-no-ios/",
"openai_whatsapp_head.png":"https://openai.com/pt-BR/index/chatgpt-whatsapp-transition/",
}
async def shots():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        ctx=await b.new_context(viewport={"width":900,"height":1400},device_scale_factor=2,locale="pt-BR",user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36")
        pg=await ctx.new_page()
        for n,u in P.items():
            try:
                await pg.goto(u,wait_until="domcontentloaded",timeout=60000); await pg.wait_for_timeout(5000)
                for t in ["Rejeitar cookies","Rejeitar","Recusar","Reject all"]:
                    try: await pg.get_by_role("button",name=t).first.click(timeout=1500); break
                    except Exception: pass
                await pg.evaluate("""()=>{document.querySelectorAll('[class*=cookie],[id*=cookie],[class*=popover],[class*=tooltip],#barra-brasil,.vlibras,[class*=vw-],div[vw]').forEach(e=>e.remove())}""")
                await pg.wait_for_timeout(800)
                await pg.screenshot(path=O+n,full_page=False); print("ok",n)
            except Exception as e: print("FAIL",n,e)
        await b.close()
asyncio.run(shots())
