# Softens the shadow, fades the picture edges and saves the site's apple images.
import sys, numpy as np
from PIL import Image, ImageFilter
def fin(f, out, crop=None, sharp=.55, pre='apple-'):
    im=Image.open(f'out/{f}.png'); a=np.array(im).astype(float); h,w=a.shape[:2]
    solid=a[...,3]>=252
    m=Image.fromarray((solid*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(3)); s=np.array(m)/255.
    sh=a[...,3]/255.; inside=np.array(m.filter(ImageFilter.MaxFilter(3)))>0
    x=np.where(inside,0,sh); wt=np.where(inside,0,1.)
    r=w/110; g=lambda v:np.array(Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)))/255.
    b=np.clip(g(x)/np.maximum(g(wt),.02),0,1); b=np.clip((b-.045)/.955,0,1)
    Y,X=np.mgrid[0:h,0:w]; box=crop or (0,0,w,h)
    e=np.minimum.reduce([(X-box[0]),(box[2]-X),(box[3]-Y)])/(.16*(box[2]-box[0])); b*=np.clip(e,0,1)**1.4
    s=np.maximum(np.array(m.filter(ImageFilter.GaussianBlur(.9)))/255., 0)
    rgb=np.array(Image.merge('RGB',im.split()[:3]).filter(ImageFilter.GaussianBlur(sharp))).astype(float)
    k=lambda v:sum(np.roll(v,(p,q),(0,1)) for p in range(-4,5) for q in range(-4,5)) # fill hairline gaps from their neighbours
    wd=k(solid.astype(float)); near=np.dstack([k(a[...,z]*solid) for z in range(3)])/np.maximum(wd,1e-3)[...,None]
    hole=~solid|(np.array(Image.fromarray(solid).convert('L').filter(ImageFilter.MinFilter(3)))==0)
    base=np.where(hole[...,None],near,rgb); al=s+b*(1-s); col=(base*s[...,None]+np.array([70,28,24])*(b*(1-s))[...,None])/np.maximum(al,1e-4)[...,None]
    o=Image.fromarray(np.dstack([col,al*255]).clip(0,255).astype(np.uint8))
    if crop:o=o.crop(crop)
    o.save(f'../../site/img/{pre}{out}.webp',quality=86,method=4); print(out,o.size)
# python finish.py bites   makes only the four matching hero frames (whole, one bite, three bites, core)
if 'bites' in sys.argv:
    for n,f in enumerate(('s0','bite','s2','s3')): fin(f,str(n),pre='bite-')
    sys.exit()
c=(110,60,670,500)
for f in ('whole1','whole2','whole3','bite3','core'): fin(f,f,c)
fin('bite','bite'); fin('bite','bite1',(217,118,1322,986)); fin('lamp','lamp')
