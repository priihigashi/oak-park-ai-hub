import sys,asyncio
from playwright.async_api import async_playwright
ts=[float(x) for x in sys.argv[1:]]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.add_init_script("window.requestAnimationFrame=()=>0;try{localStorage.setItem('recados','0')}catch(e){}")
    await pg.goto('file:///home/claude/hub/stf_v17_2/index.html',wait_until='load')
    await pg.evaluate("document.fonts.ready")
    await pg.add_style_tag(content="#palco{position:fixed!important;left:0!important;top:0!important;transform:none!important;z-index:99999} .rec-box{display:none!important}")
    await pg.evaluate("()=>{const P=document.getElementById('palco');document.body.appendChild(P);document.body.style.margin='0'}")
    for t in ts:
      await pg.evaluate("async t=>{desenhar(t);document.querySelectorAll('#palco .rec-box').forEach(e=>e.remove());const im=[...document.querySelectorAll('#palco img')];await Promise.all(im.map(x=>x.decode?x.decode().catch(()=>{}):0))}",t)
      await pg.screenshot(path=f'/tmp/s_{t}.jpg',type='jpeg',quality=80,clip={'x':0,'y':0,'width':1080,'height':1920})
    await b.close()
asyncio.run(main())
