import sys,subprocess,os,shutil
from playwright.sync_api import sync_playwright
FPS=24
ids=sys.argv[1:]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':540,'height':960})
  for i in ids:
    pg.goto(f'file://'+os.path.abspath(f'{i}.html')+'?cap=1'); pg.wait_for_function('window.__pronto===true')
    dur=pg.evaluate('window.DUR'); d=f'/tmp/q{i}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    n=int(dur*FPS)
    for k in range(n):
      pg.evaluate(f'window.__ir({k/FPS})'); pg.screenshot(path=f'{d}/{k:04d}.png')
    pg.evaluate(f'window.__ir({dur*0.62})'); pg.screenshot(path=f'{i}.jpg',type='jpeg',quality=88)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate',str(FPS),'-i',f'{d}/%04d.png','-c:v','libx264','-pix_fmt','yuv420p','-crf','26','-preset','veryfast','-movflags','+faststart',f'{i}.mp4'],check=True)
    print(i,n,os.path.getsize(f'{i}.mp4'))
  b.close()
