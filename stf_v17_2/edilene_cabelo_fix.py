import numpy as np, sys
from PIL import Image, ImageFilter
def fix(src, dst, band_frac=0.09, topo=0.6):
    im=Image.open(src).convert('RGBA'); a=np.asarray(im).astype(float)
    rgb,al=a[...,:3],a[...,3]/255
    W,H=im.size; band=max(6,int(band_frac*W))
    # região perto da borda: alpha erodido 'band' px
    m=Image.fromarray((al>0.5).astype(np.uint8)*255)
    inner=np.asarray(m.filter(ImageFilter.MinFilter(2*(band//2)+1)))>0
    near=(~inner)&(al>0.02)
    yy=np.arange(H)[:,None]*np.ones((1,W)); near=near&(yy<topo*H)
    mx,mn=rgb.max(-1),rgb.min(-1); sat=(mx-mn)/(mx+1e-6); lum=rgb.mean(-1)
    # quão "fundo claro" é o pixel: claro e sem cor
    wscore=np.clip((lum-95)/70,0,1)*np.clip((0.40-sat)/0.22,0,1)
    keep=1-wscore*near
    al2=al*keep
    # some um pouco a franja: erode 1px e esfuma
    A=Image.fromarray((al2*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    al3=np.asarray(A)/255; al3=np.where(near|((~inner)&(yy<topo*H)), np.minimum(al3,al2), al2)
    # descontaminar: puxa a cor dos semi-transparentes da borda pra escuro (cor do cabelo)
    edge=near&(al3<0.9)&(wscore>0.05)
    rgb2=rgb.copy(); rgb2[edge]=rgb[edge]*0.75
    out=np.dstack([rgb2,al3*255]).clip(0,255).astype(np.uint8)
    Image.fromarray(out,'RGBA').save(dst,'WEBP',quality=92,method=6)
for args in [('/tmp/ed_edilene.webp','edilene.webp',.09),('/tmp/ed_edilene_cab.webp','edilene_cab.webp',.09),('/tmp/ed_edilene_h.webp','edilene_h.webp',.08,.75),('/home/claude/hub/stf_v17_2/a/edilene_fix.webp','edilene_fix.webp',.09)]:
    fix(*args)
from PIL import Image
fs=['edilene.webp','edilene_cab.webp','edilene_h.webp','edilene_fix.webp']
Wd=Image.new('RGB',(4*530,1440),(0,0,0))
for i,f in enumerate(fs):
    for row,col in enumerate([(255,83,171),(244,201,130)]):
        im=Image.open(f).convert('RGBA'); im.thumbnail((525,700)); bg=Image.new('RGBA',im.size,col+(255,)); bg.alpha_composite(im); Wd.paste(bg.convert('RGB'),(i*530,row*720))
Wd.save('/tmp/ed2.jpg')
