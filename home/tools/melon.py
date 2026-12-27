# Watermelon pieces. python melon.py skin|green|edge (add 'phone' for the phone shape)|ball|face   (run from home/tools)
import sys, numpy as np
from PIL import Image, ImageFilter
N=sys.argv[1]; rng=np.random.default_rng(11)
F='../../pack/frames_a/6 watermelon slice/frame-0%02d.webp'; fr=lambda k:np.array(Image.open(F%k).convert('RGB')).astype(float)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def noise(W,H,sx,sy=None,r=rng):
    sy=sy or sx; return np.array(Image.fromarray((r.random((int(H/sy)+3,int(W/sx)+3))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255.-.5
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def flesh(W,H,P=150):
    src=[(fr(68),(230,300,560,560)),(fr(68),(800,300,1150,560)),(fr(63),(60,150,400,440)),(fr(63),(900,150,1200,440))]
    w=np.minimum(np.arange(P),np.arange(P)[::-1])/(P/2); m=(w[:,None]*w[None])**1.3+1e-4
    acc=np.zeros((H+P,W+P,3)); wt=np.zeros((H+P,W+P,1)); low=[np.array(Image.fromarray(s.astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))).astype(float) for s,_ in src]
    for y in range(0,H+1,46):
        for x in range(0,W+1,46):
            i=rng.integers(0,len(src)); s,b=src[i]; q=100; px=rng.integers(b[0],b[2]-q); py=rng.integers(b[1],b[3]-q); t=s[py:py+q,px:px+q]-low[i][py:py+q,px:px+q]
            t=np.dstack([np.array(Image.fromarray(t[...,c].astype(np.float32)).resize((P,P),Image.BICUBIC)) for c in range(3)]); t=t[:,::-1] if rng.random()<.5 else t
            acc[y:y+P,x:x+P]+=t*m[...,None]; wt[y:y+P,x:x+P]+=(m**2)[...,None]
    d=(acc/np.sqrt(np.maximum(wt,1e-6)))[P//2:P//2+H,P//2:P//2+W]; return np.array([240,106,92.])+d*.8+noise(W,H,170)[...,None]*np.array([14,30,26.]), d
S=fr(58); T=[(192,473,37,19,-39),(291,531,38,20,-39),(476,574,38,15,107),(572,572,38,25,92),(733,553,39,23,84),(858,546,41,13,66),(959,517,38,26,52),(1056,501,38,21,38),(1142,441,35,20,38)]
def seed(a,x,y,n,size,turn=0.):
    sx,sy,l,b,t=T[n]; R=60; yy,xx=np.mgrid[-R:R,-R:R]; t=np.radians(t); p=xx*np.cos(t)+yy*np.sin(t); q=-xx*np.sin(t)+yy*np.cos(t); m=np.clip((1.16-np.hypot(p/l,q/b))/.2,0,1)*255; z=int(size)
    rs=lambda v:np.array(Image.fromarray(v.astype(np.uint8)).resize((z,z),Image.LANCZOS).rotate(turn,Image.BICUBIC)).astype(float)
    im=rs(S[sy-R:sy+R,sx-R:sx+R]); mk=rs(m)[...,None]/255.; x0,y0=int(x-z/2),int(y-z/2)
    if x0<0 or y0<0 or x0+z>a.shape[1] or y0+z>a.shape[0]: return
    a[y0:y0+z,x0:x0+z]=a[y0:y0+z,x0:x0+z]*(1-mk)+im*mk
def stripes(phase,along,W,H,hi='#3b6741',lo='#1e3c29',f=1.):
    # broad dark stripes with torn edges and fine pale veins between them
    j=noise(W,H,70*f,26*f)*1.5+noise(W,H,24*f,13*f)*1.1+noise(W,H,9*f,6*f)*.55
    v=np.cos(phase+j*.95); d=ss(-.12,.22,v); mid=ss(.72,.95,v)
    c=hx(hi)*(1-d[...,None])+hx(lo)*d[...,None]; c=c*(1-mid[...,None]*.35)+hx('#2b5536')*mid[...,None]*.35
    vein=np.abs(noise(W,H,46*f,30*f)+noise(W,H,16*f,14*f)*.5); c+=((vein<.018)*(1-d))[...,None]*np.array([9,13,8.])
    return c*(1+noise(W,H,3,3)[...,None]*.06+noise(W,H,300,200)[...,None]*.16)
save=lambda a,al,f,q=80:(Image.fromarray(np.dstack([a.clip(0,255),al.clip(0,1)*255]).astype(np.uint8)).save(f'../site/img/{f}.webp',quality=q,method=4),print(f,a.shape))
L=lambda c:(lambda f:.2126*f[...,0]+.7152*f[...,1]+.0722*f[...,2])(np.where(c/255<=.03928,c/255/12.92,((c/255+.055)/1.055)**2.4))
if N.startswith(('skin','green')):
    ph=N.endswith('phone'); W,H,U=(1200,1700,2.6) if ph else (2880,1100,2.)
    Y,X=np.mgrid[0:H,0:W].astype(float); u=X/W; C=W*.066; dip=C*.642*4*u*(1-u); sl=C*.642*4*(1-2*u)/W; d=(Y-dip)/np.sqrt(1+sl**2)/U
    # stripes fan out from a point high above, like the side of a very large melon
    px=(u-.5)*W/U; py=(Y/U)+(420 if ph else 1500); fan=np.arctan2(px,py)*(23 if ph else 62)
    G=N.startswith('green'); a=stripes(fan,None,W,H,f=U/1.35,**(dict(hi='#345745',lo='#2a4637') if G else {}))
    print(N,'cream text on lightest stripe',round((L(hx('#FEF7F1'))+.05)/(np.percentile(L(a),99)+.05),2))
    a+=np.exp(-((d-9)/6)**2)[...,None]*28*(1+noise(W,H,260,60)[...,None]); a*=(1-.45*np.exp(-np.clip(d,0,None)/3.))[...,None]
    save(a,np.clip(d*U/1.4+.5,0,1),('green' if G else 'skin')+('-phone' if ph else '-wide'))
if N.startswith('edge'):
    # version 2: rind and red flesh that hang under the green, cut to the same curve at the bottom
    ph=N.endswith('phone'); W,H,U=(1200,620,2.6) if ph else (2880,620,2.)
    Y,X=np.mgrid[0:H,0:W].astype(float); u=X/W; C=W*.066; par=C*.642*4*u*(1-u); sl=C*.642*4*(1-2*u)/W; n=np.sqrt(1+sl**2)
    d=(Y-par)/n/U; thick=(H-C*.642-6)/U; b=thick-d; a,det=flesh(W,H)
    k=18 if not ph else 7
    for i in range(k):
        ux=(i+.5)/k+rng.uniform(-.008,.008); seed(a,ux*W,C*.642*4*ux*(1-ux)+(74+rng.uniform(-7,7))*U,min(8,int((i+rng.uniform(.1,.9))/k*9)),120*U*rng.uniform(.42,.5))
    e=d+noise(W,H,60)*5+noise(W,H,16)*2.5; st=[(0,'#8db35f'),(7,'#b9cf8d'),(16,'#e6ecc8'),(24,'#f3e6cf'),(33,'#f6b9a0')]
    r=np.dstack([np.interp(np.clip(e,0,33),[s for s,_ in st],[hx(c)[i] for _,c in st]) for i in range(3)])+det*.35; kk=ss(23,41,e)[...,None]; a=r*(1-kk)+a*kk
    a*=(1-.22*np.exp(-np.clip(b,0,None)/7))[...,None]; save(a,np.clip(d*U/1.4+.5,0,1)*np.clip((b+noise(W,H,40,40)*2)*U/1.4,0,1),'edge-phone' if ph else 'edge-wide')
if N=='ball':
    n=900; Y,X=np.mgrid[0:n,0:n].astype(float); x=(X-n/2)/(n/2-3); y=(Y-n/2)/(n/2-3); r=np.hypot(x,y); z=np.sqrt(np.clip(1-r*r,0,1))
    # melon lying on its side, seen a little toward the stem end
    t=np.radians(58); p=np.array([np.cos(t)*1.,.35,.0]); ax=np.array([.42,-.62,.66]); ax/=np.linalg.norm(ax); e1=np.cross(ax,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1)
    lon=np.arctan2(x*e2[0]+y*e2[1]+z*e2[2],x*e1[0]+y*e1[1]+z*e1[2]); pol=x*ax[0]+y*ax[1]+z*ax[2]
    a=stripes(lon*11,None,n,n,hi='#6f9f58',lo='#1f4229',f=1.15); s=ss(.985,.998,pol)[...,None]; a=a*(1-s)+hx('#a99a5c')*s; a*=(1-.35*ss(.93,.985,pol)*(1-ss(.985,.99,pol)))[...,None]
    save(a,np.clip((1-r)*(n/2)/1.4+.5,0,1),'ball',82)
if N=='face':
    n=900; Y,X=np.mgrid[0:n,0:n].astype(float); x=X-n/2; y=Y-n/2; r=np.hypot(x,y); R=n/2-3; d=(R-r)/2.; a,det=flesh(n,n)
    core=np.exp(-(r/(R*.3))**2)[...,None]; a=a*(1-core*.25)+hx('#f8a08e')*core*.25
    for rad,k in((.64,17),(.40,9)):
        for i in range(k):
            t=2*np.pi*(i+.5*(rad<.5))/k+rng.uniform(-.06,.06); q=rad+rng.uniform(-.025,.025); m=int(rng.integers(0,9)); seed(a,n/2+np.cos(t)*q*R,n/2+np.sin(t)*q*R,m,120*2*rng.uniform(.4,.46),turn=T[m][4]-np.degrees(t))
    e=d+noise(n,n,60)*4+noise(n,n,16)*2; st=[(0,'#23462a'),(5,'#2f5e33'),(8,'#7fa555'),(14,'#b9cf8d'),(21,'#e6ecc8'),(27,'#f3e6cf'),(35,'#f6b9a0')]
    c=np.dstack([np.interp(np.clip(np.where(d<7,d,e),0,35),[s for s,_ in st],[hx(v)[i] for _,v in st]) for i in range(3)])+det*.35; k=ss(26,42,e)[...,None]; a=c*(1-k)+a*k
    save(a,np.clip((R-r)/1.4+.5,0,1),'face',82)
