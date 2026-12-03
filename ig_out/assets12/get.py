import urllib.request, os, asyncio
os.makedirs("ig_out/assets12/img",exist_ok=True)
U={
"plenario2024.jpg":"https://www.camara.leg.br/midias/image/2024/07/img20240710200437990-768x473.jpg",
"whatsapp_chatgpt.jpg":"https://s2-epocanegocios.glbimg.com/JzaqEamLrMPgTfDMNw7jdcYy8UA%3D/0x0%3A739x1600/600x0/smart/filters%3Agifv%28%29%3Astrip_icc%28%29/i.s3.glbimg.com/v1/AUTH_e536e40f1baf4c1a8bf1ed12d20577fd/internal_photos/bs/2024/V/1/ZvYBXyRxe3IA6O3BqXQw/imagem-do-whatsapp-de-2024-12-19-a-s-12.25.52-06595992.jpg",
"appstore_og.jpg":"https://developer.apple.com/news/images/og/search-ads-latam-og.jpg",
"congresso_wiki.jpg":"https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/Congresso_Nacional_%28Brasil%29.jpg/1280px-Congresso_Nacional_%28Brasil%29.jpg",
"congresso_wiki2.jpg":"https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/Pal%C3%A1cio_do_Congresso_Nacional_-_Bras%C3%ADlia.jpg/1280px-Pal%C3%A1cio_do_Congresso_Nacional_-_Bras%C3%ADlia.jpg",
}
for n,u in U.items():
    try:
        r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (Macintosh) Chrome/120"})
        open("ig_out/assets12/img/"+n,"wb").write(urllib.request.urlopen(r,timeout=30).read()); print("ok",n)
    except Exception as e: print("FAIL",n,e)
from playwright.async_api import async_playwright
P={
"cade_whatsapp.png":"https://www.gov.br/cade/pt-br/assuntos/noticias/cade-abre-inquerito-contra-meta-e-aplica-medida-preventiva-suspendendo-novos-termos-do-whatsapp-sobre-ia",
"cade_tribunal.png":"https://www.gov.br/cade/pt-br/assuntos/noticias/tribunal-do-cade-mantem-medida-preventiva-sobre-novos-termos-de-uso-do-whatsapp",
"openai_whatsapp.png":"https://openai.com/pt-BR/index/chatgpt-whatsapp-transition/",
"apple_brasil.png":"https://www.apple.com/br/newsroom/2026/06/apple-announces-changes-to-ios-in-brazil/",
"cade_apple.png":"https://www.gov.br/cade/pt-br/assuntos/noticias/cade-forma-maioria-pela-homologacao-de-tcc-em-investigacao-sobre-praticas-da-apple-no-ios/",
"camara_quemsao.png":"https://www.camara.leg.br/deputados/quem-sao",
}
async def shots():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={"width":1080,"height":1600},device_scale_factor=1,user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36",locale="pt-BR")
        for n,u in P.items():
            try:
                await pg.goto(u,wait_until="networkidle",timeout=45000); await pg.wait_for_timeout(2500)
                await pg.screenshot(path="ig_out/assets12/img/"+n,full_page=False)
                t=await pg.inner_text("body"); open("ig_out/assets12/img/"+n+".txt","w").write(t[:6000]); print("ok",n)
            except Exception as e: print("FAIL",n,e)
        await b.close()
asyncio.run(shots())
