import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.add_init_script("window.requestAnimationFrame=()=>0;try{localStorage.setItem('recados','0')}catch(e){}")
    await pg.goto('file:///home/claude/render/index.html',wait_until='load')
    await pg.evaluate("document.fonts.ready")
    await pg.add_style_tag(content="#palco{position:fixed!important;left:0!important;top:0!important;transform:none!important;z-index:99999} .rec-box{display:none!important} #palco .leg{display:none!important}")
    await pg.evaluate("()=>{const P=document.getElementById('palco');document.body.appendChild(P);document.body.style.margin='0'}")
    r=await pg.evaluate("""async()=>{desenhar(0);
      const all=[...document.querySelectorAll('#palco div')];
      const q=all.filter(d=>d.textContent.trim().startsWith('Governo atual')&&d.textContent.includes('Quem indica')).pop();
      let info='nf';
      if(q){const box=q.closest('.ab')||q; box.querySelectorAll('svg').forEach(s=>s.remove());
        box.style.left='0';box.style.right='0';box.style.width='100%';box.style.textAlign='center';
        box.querySelectorAll('.tx').forEach(t=>{t.style.textAlign='center';t.style.marginLeft='auto';t.style.marginRight='auto'});
        info=box.outerHTML.slice(0,300)}
      const im=[...document.querySelectorAll('#palco img')];await Promise.all(im.map(x=>x.decode?x.decode().catch(()=>{}):0));return info}""")
    print(r)
    await pg.screenshot(path='capa_stf_v17_2.jpg',type='jpeg',quality=95,clip={'x':0,'y':0,'width':1080,'height':1920})
    await b.close()
asyncio.run(main())
