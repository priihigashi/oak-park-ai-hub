import sys,os,json,asyncio
from playwright.async_api import async_playwright
FPS=30; FAST_END=23.726; END=114.77; BOOST=1.05
start=int(sys.argv[1]); stop=int(sys.argv[2]); out=sys.argv[3]
os.makedirs(out,exist_ok=True)
nA=int(round(FAST_END/BOOST*FPS))
def tof(i): return i/FPS*BOOST if i<nA else FAST_END+(i-nA)/FPS
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.add_init_script("window.requestAnimationFrame=()=>0;try{localStorage.setItem('recados','0')}catch(e){}")
    await pg.goto('file:///home/claude/render/index.html',wait_until='load')
    await pg.evaluate("document.fonts.ready")
    await pg.add_style_tag(content="body>*:not(#box){} #palco{position:fixed!important;left:0!important;top:0!important;transform:none!important;z-index:99999} .rec-box{display:none!important}")
    await pg.evaluate("()=>{const P=document.getElementById('palco');document.body.appendChild(P);document.body.style.margin='0';document.body.style.background='#000'}")
    pal=await pg.query_selector('#palco')
    for i in range(start,stop):
      t=tof(i)
      if t>END: break
      await pg.evaluate("async t=>{desenhar(t);document.querySelectorAll('#palco .rec-box').forEach(e=>e.remove());const im=[...document.querySelectorAll('#palco img')];await Promise.all(im.map(x=>x.decode?x.decode().catch(()=>{}):0))}",t)
      await pg.screenshot(path=f'{out}/f{i:05d}.jpg',type='jpeg',quality=90,clip={'x':0,'y':0,'width':1080,'height':1920})
    await b.close()
asyncio.run(main())
