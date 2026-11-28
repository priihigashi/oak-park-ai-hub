import asyncio,json,sys
from playwright.async_api import async_playwright
T0=200.0
I=lambda **k:k
itens=[I(nome="Edilene Lôbo",foto="img:edilene",n="1ª",txt="negra no TSE · doutora",x=110,y=500,w=240,rot=-2,big=1,t=T0+1),
 I(nome="Vera Lúcia Araújo",foto="img:vera",n="40+",txt="anos de advocacia",x=420,y=490,w=240,rot=1.5,big=1,t=T0+4),
 I(nome="Adriana Cruz",foto="img:adriana",n="25+",txt="anos de juíza · 1ª negra no topo do CNJ",x=730,y=500,w=240,rot=-1,big=1,t=T0+6.5),
 I(nome="Lívia Vaz",foto="img:livia",n="22",txt="anos de promotora · top 100 do mundo",x=255,y=850,w=240,rot=2,big=1,t=T0+11.5),
 I(nome="Flávia Martins",foto="img:flavia",n="1ª",txt="juíza-ouvidora do STF",x=585,y=850,w=240,rot=-1.5,big=1,t=T0+16),
 I(nome="Maria Elizabeth",foto="img:elizabeth",n="1ª",txt="mulher a presidir o STM",x=115,y=1195,w=170,rot=1,t=T0+19),
 I(nome="Estela Aranha",foto="img:estela",txt="direitos digitais no MJ",x=328,y=1195,w=170,rot=-2,t=T0+22),
 I(nome="Verônica Sterman",foto="img:veronica",n="2ª",txt="mulher no STM",x=542,y=1195,w=170,rot=1.5,t=T0+22.6),
 I(nome="Regina Costa",foto="img:regina",n="35",txt="anos de juíza",x=755,y=1195,w=170,rot=-1,t=T0+23.2)]
scene={"type":"card","start":T0,"end":T0+27,"card":"pcolagem","legenda_estilo":"sem-fundo","title":"Peso da carreira",
 "source":"CNJ; MPBA; TSE; STF; STM; OAB; Correio Braziliense; CNN; Agência Brasil. Anos até 2026",
 "campos":{"rotulo":"Carreira, não só tribunal","serie":"Elas","fundo":"img:f_stf_plen","titulo":"O peso da carreira delas","destaque":"carreira",
  "itens":itens}}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.add_init_script("window.requestAnimationFrame=()=>0;try{localStorage.setItem('recados','0')}catch(e){}")
    await pg.goto('file:///home/claude/render/index.html',wait_until='load')
    await pg.evaluate("document.fonts.ready")
    await pg.add_style_tag(content="#palco{position:fixed!important;left:0!important;top:0!important;transform:none!important;z-index:99999} .rec-box{display:none!important} ")
    await pg.evaluate("()=>{const P=document.getElementById('palco');document.body.appendChild(P);document.body.style.margin='0'}")
    await pg.evaluate("s=>{M.scenes.push(s);try{resolveImgs({scenes:[s]})}catch(e){console.log(e)}}",scene)
    for k,t in enumerate([T0+7.5,T0+19.5,T0+25.5]):
      await pg.evaluate("async t=>{desenhar(t);const im=[...document.querySelectorAll('#palco img')];await Promise.all(im.map(x=>x.decode?x.decode().catch(()=>{}):0))}",t)
      await pg.screenshot(path=f'col{k}.jpg',type='jpeg',quality=85,clip={'x':0,'y':0,'width':1080,'height':1920})
    await b.close()
asyncio.run(main())
