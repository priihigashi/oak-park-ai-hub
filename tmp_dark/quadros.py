import urllib.request,io,math
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
V=[l.split()[0] for l in open('tmp_dark/yt.txt') if l.strip()]
def f(v):
    o=[]
    for n in ('oardefault','oar1','oar2','oar3'):
        try:
            b=urllib.request.urlopen(f'https://i.ytimg.com/vi/{v}/{n}.jpg',timeout=12).read()
            if len(b)>2500: o.append(Image.open(io.BytesIO(b)).convert('RGB'))
        except Exception: pass
    return v,o
R=list(ThreadPoolExecutor(8).map(f,V)); W,H=230,409; import os; os.makedirs('lote_out',exist_ok=True)
S=Image.new('RGB',(8*W,math.ceil(len(R)/2)*(H+16)),'white'); d=ImageDraw.Draw(S)
for i,(v,o) in enumerate(R):
    x0=(i%2)*4*W; y=(i//2)*(H+16); d.text((x0+4,y+2),v,fill='black')
    for k,im in enumerate(o[:4]): S.paste(im.resize((W-4,H)),(x0+k*W,y+15))
S.save('lote_out/yt_quadros.jpg',quality=80); print([(v,len(o)) for v,o in R])
