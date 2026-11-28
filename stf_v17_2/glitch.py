import sys,asyncio,io
from playwright.async_api import async_playwright
from PIL import Image, ImageChops, ImageStat
t0=float(sys.argv[1]);t1=float(sys.argv[2]);out=sys.argv[3]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.add_init_script("window.requestAnimationFrame=()=>0;try{localStorage.setItem('recados','0')}catch(e){}")
    await pg.goto('file:///home/claude/render/index.html',wait_until='load')
    await pg.evaluate("document.fonts.ready")
    await pg.add_style_tag(content="#palco{position:fixed!important;left:0!important;top:0!important;transform:none!important;z-index:99999} .rec-box{display:none!important}")
    await pg.evaluate("()=>{const P=document.getElementById('palco');document.body.appendChild(P);document.body.style.margin='0'}")
    prev=None;t=t0;i=0
    while t<=t1:
      await pg.evaluate("async t=>{desenhar(t);const im=[...document.querySelectorAll('#palco img')];await Promise.all(im.map(x=>x.decode?x.decode().catch(()=>{}):0))}",t)
      im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=70,clip={'x':0,'y':0,'width':1080,'height':1920}))).convert('L').resize((270,480))
      if prev:
        d=ImageStat.Stat(ImageChops.difference(im,prev)).mean[0]
        print(f'{t:.3f} {d:.2f}',flush=True)
      im.save(f'{out}/g{i:04d}.png');prev=im;t+=1/30;i+=1
    await b.close()
asyncio.run(main())
