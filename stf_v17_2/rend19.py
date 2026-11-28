import sys,os,json,asyncio
from playwright.async_api import async_playwright
FPS=30
TR=[[0,23.56,1.10],[23.56,126.811,1.05],[126.811,137.777,1.15],[137.777,147.618,1.20]]
r0=0
for x in TR: x.append(r0); r0+=(x[1]-x[0])/x[2]
def toC(r):
    for x in TR:
        if r < x[3]+(x[1]-x[0])/x[2]: return x[0]+(r-x[3])*x[2]
    x=TR[-1]; return x[0]+(r-x[3])*x[2]
start=int(sys.argv[1]); stop=int(sys.argv[2]); out=sys.argv[3]
os.makedirs(out,exist_ok=True)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.add_init_script("window.requestAnimationFrame=()=>0;try{localStorage.setItem('recados','0')}catch(e){}")
    await pg.goto('file:///home/claude/render/index.html',wait_until='load')
    await pg.evaluate("document.fonts.ready")
    await pg.add_style_tag(content="#palco{position:fixed!important;left:0!important;top:0!important;transform:none!important;z-index:99999} .rec-box{display:none!important}")
    await pg.evaluate("()=>{const P=document.getElementById('palco');document.body.appendChild(P);document.body.style.margin='0';document.body.style.background='#000'}")
    for i in range(start,stop):
      t=toC(i/FPS)
      await pg.evaluate("async t=>{desenhar(t);document.querySelectorAll('#palco .rec-box').forEach(e=>e.remove());const im=[...document.querySelectorAll('#palco img')];await Promise.all(im.map(x=>x.decode?x.decode().catch(()=>{}):0))}",t)
      await pg.screenshot(path=f'{out}/f{i:05d}.jpg',type='jpeg',quality=92,clip={'x':0,'y':0,'width':1080,'height':1920})
    await b.close()
asyncio.run(main())
