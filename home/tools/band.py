# Builds the watermelon band under the doctors from the supplied slice film: real flesh and seeds, rind along the card's curve.
# python band.py wide|phone   (run from home/tools)
import sys, numpy as np
from PIL import Image, ImageFilter
N=sys.argv[1]; W,H,U=(2880,1000,2.) if N=='wide' else (1200,1300,2.6)       # U = picture pixels per screen pixel
F='../../pack/frames_a/6 watermelon slice/frame-0%02d.webp'; fr=lambda k:np.array(Image.open(F%k).convert('RGB')).astype(float)
rng=np.random.default_rng(5); blur=lambda a,r:np.dstack([np.array(Image.fromarray(a[...,i].clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))) for i in range(3)]).astype(float)
# 1 flesh: overlap soft-edged patches of real flesh
src=[(fr(58),(560,350,860,460)),(fr(68),(230,300,560,560)),(fr(68),(800,300,1150,560)),(fr(63),(60,150,400,440)),(fr(63),(900,150,1200,440))]
P=150; w=np.minimum(np.arange(P),np.arange(P)[::-1])/(P/2); m=(w[:,None]*w[None])**1.3+1e-4
acc=np.zeros((H+P,W+P,3)); wt=np.zeros((H+P,W+P,1)); mean=np.array([243,121,103.])
low=[blur(s,40) for s,_ in src]
for y in range(0,H+P-P+1,46):
    for x in range(0,W+P-P+1,46):
        i=rng.integers(1,len(src)); s,b=src[i]; q=100; px=rng.integers(b[0],b[2]-q); py=rng.integers(b[1],b[3]-q)
        t=s[py:py+q,px:px+q]-low[i][py:py+q,px:px+q]
        t=np.dstack([np.array(Image.fromarray(t[...,c].astype(np.float32)).resize((P,P),Image.BICUBIC)) for c in range(3)])
        if rng.random()<.5:t=t[:,::-1]
        acc[y:y+P,x:x+P]+=t*m[...,None]; wt[y:y+P,x:x+P]+=(m**2)[...,None]
det=(acc/np.sqrt(np.maximum(wt,1e-6)))[P//2:P//2+H,P//2:P//2+W]
n=lambda s:np.array(Image.fromarray((rng.random((H//s+3,W//s+3))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255.-.5
a=mean+det*.72+(n(170)[...,None]*np.array([16,34,30.]))
# 2 the curve
Y,X=np.mgrid[0:H,0:W].astype(float); u=X/W; C=W*.066; top=C*.642*4*u*(1-u); slope=C*.642*4*(1-2*u)/W; d=(Y-top)/np.sqrt(1+slope**2)/U
# 3 seeds: nine real seeds, each cut by hand with a sliver of its red hollow. (frame x, y, half length, half width, tilt)
S=fr(58); T=[(192,473,37,19,-39),(291,531,38,20,-39),(476,574,38,15,107),(572,572,38,25,92),(733,553,39,23,84),(858,546,41,13,66),(959,517,38,26,52),(1056,501,38,21,38),(1142,441,35,20,38)]
k=15 if N=='wide' else 7; R=60; yy,xx=np.mgrid[-R:R,-R:R]
for i in range(k):
    ux=(i+.5)/k+rng.uniform(-.007,.007); dd=61+rng.uniform(-6,6); x,y,l,b,t=T[min(8,int((i+rng.uniform(.1,.9))/k*9))]; t=np.radians(t)
    p=xx*np.cos(t)+yy*np.sin(t); q=-xx*np.sin(t)+yy*np.cos(t); m0=np.clip((1.16-np.hypot(p/l,q/b))/.2,0,1)
    sz=int(2*R*U*rng.uniform(.40,.46)); rs=lambda z:np.array(Image.fromarray(z.astype(np.uint8)).resize((sz,sz),Image.LANCZOS)).astype(float)
    im=rs(S[y-R:y+R,x-R:x+R]); mk=rs(m0*255)/255.
    x0=int(ux*W-sz/2); y0=int(C*.642*4*ux*(1-ux)+dd*U-sz/2)
    a[y0:y0+sz,x0:x0+sz]=a[y0:y0+sz,x0:x0+sz]*(1-mk[...,None])+im*mk[...,None]
# 4 rind, colours read from the film: dark skin, green, pale, then into the red
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float); wob=n(60)*5+n(16)*2.5; e=d+wob
st=[(0,'#23462a'),(7,'#2f5e33'),(10,'#7fa555'),(17,'#b9cf8d'),(25,'#e6ecc8'),(31,'#f3e6cf'),(39,'#f6b9a0')]
r=np.dstack([np.interp(np.clip(np.where(d<9,d+n(24)*3,e),0,39),[s for s,_ in st],[hx(c)[i] for _,c in st]) for i in range(3)])+det*.35
k=np.clip((e-31)/16,0,1)[...,None]; k=k*k*(3-2*k); a=r*(1-k)+a*k
shine=np.exp(-((d-3.2)/1.3)**2)[...,None]*(.25+n(200)[...,None]*.5); a=a+shine*60
al=np.clip(d*U/1.4+.5,0,1)*255
Image.fromarray(np.dstack([a.clip(0,255),al]).astype(np.uint8)).save(f'../site/img/band-{N}.webp',quality=80,method=4)
L=lambda c:(lambda f:.2126*f[...,0]+.7152*f[...,1]+.0722*f[...,2])(np.where(c/255<=.03928,c/255/12.92,((c/255+.055)/1.055)**2.4))
print(N,'night text on dark flesh',round((np.percentile(L(a[int(C)+int(90*U):]),3)+.05)/(L(hx('#121B14'))+.05),2))
