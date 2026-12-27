# Draws our own wide watermelon slice (flat cut on top, rind below) for text to sit on. python slice.py wide|deep
import sys, numpy as np
from PIL import Image, ImageFilter
rng=np.random.default_rng(7); NAME=sys.argv[1]; w,h={'wide':(2400,650),'deep':(1300,1000)}[NAME]; n0=19 if NAME=='wide' else 13
def noise(sx,sy,a=1.):
    n=Image.fromarray((rng.random((max(2,h//sy),max(2,w//sx)))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC); return (np.array(n)/255.-.5)*a
Y,X=np.mgrid[0:h,0:w].astype(float); cx=w/2; top=26
u=(X-cx)/(w/2-14); v=(Y-top)/(h-top-16)
wob=noise(300,300,.012)
r=(np.abs(u)**2.15+np.clip(v,0,None)**2.15)**(1/2.15)+wob           # 1 at the skin
d=(1-r)*430                                                         # rough distance in from the skin, px
C=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def mix(a,b,t): t=np.clip(t,0,1)[...,None]; return a*(1-t)+b*t
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
ang=np.arctan2(v,u)
grain=noise(5,5,.5)+noise(14,14,.6)+noise(40,30,.5)
fib=sum(np.sin(ang*k+noise(200,200,7))*.5 for k in(70,113))*.12     # fibres run toward the rind
flesh=mix(C('#f0726b')+0*X[...,None],C('#f58a7d'),.5+noise(260,200,1.5))
flesh=mix(flesh,C('#ea5f5c'),ss(150,330,d)*.45)
flesh=flesh*(1+(grain*.10+fib*.12)[...,None])
glint=(noise(4,4,1)>.44)&(noise(30,30,1)>.05); g=np.array(Image.fromarray((glint*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)))/255.
flesh=mix(flesh,C('#ffd9cf'),g*.55)
col=mix(flesh,C('#f9b9a8'),1-ss(52,96,d+grain*14)); col=mix(col,C('#f6efd2'),1-ss(36,62,d+grain*6)); col=mix(col,C('#d5e3a8'),1-ss(17,36,d))
stripe=ss(-.15,.25,np.sin(ang*64+noise(34,34,2.4)+noise(12,12,1.2)))
skin=mix(C('#2f5a35')+0*X[...,None],C('#7ea65a'),stripe*.55); col=mix(col,skin,1-ss(11,16,d))
# seeds: two rows along the rind, leaving the middle clear for words
im=Image.fromarray(col.clip(0,255).astype(np.uint8)); a=np.array(im).astype(float)
def seed(x,y,rot,L):
    B=L*.56; dx,dy=X-x,Y-y; c,s=np.cos(rot),np.sin(rot); p=dx*c+dy*s; q=-dx*s+dy*c; t=np.clip((p/L+1)/2,0,1)
    b=B*(.42+.72*t); e=np.sqrt((p/L)**2+(q/b)**2)
    sh=np.clip(1.5-np.sqrt((p/(L*1.22))**2+(q/(b*1.3))**2)*1.15,0,1)*.42; box=np.abs(dx)+np.abs(dy)<L*4
    m=np.clip((1-e)*L*.6,0,1)*box; global a
    a=mix(a,C('#a5302f'),sh*box); k=mix(C('#2a1510')+0*a,C('#6b3a26'),np.clip(.55-q/b*.6,0,1)*.6); a=mix(a,k,m)
    hi=np.clip(1-np.sqrt(((p-L*.2)/(L*.38))**2+((q+b*.38)/(b*.2))**2),0,1); a=mix(a,C('#f3cdb8'),hi*.75*m)
for off,n,j in((.80,n0,0),):
    for i in range(n):
        t=np.pi*(i+.5+j*0)/n+rng.uniform(-.02,.02); o=off+rng.uniform(-.014,.014); cs,sn=np.cos(t),np.sin(t)
        k=o/((abs(cs)**2.15+sn**2.15)**(1/2.15)); x=cx+cs*k*(w/2-14); y=top+sn*k*(h-top-16)
        if y<top+h*(.2 if NAME=='wide' else .42) or (off<.7 and abs(cs)<.93 and sn<.8): continue
        if off<.7 and .25<abs(cs): continue
        seed(x,y,np.arctan2(sn*(h),cs*(w/2))+rng.uniform(-.2,.2),rng.uniform(19,24))
# the cut top edge: a thin bright lip
lip=np.exp(-((Y-top-5)/5)**2); a=mix(a,C('#ffd3c6'),lip*.6*(d>30))
al=np.clip((1-r)*430/1.6+.5,0,1)*np.clip((Y-top-noise(90,400,5))/1.6+.5,0,1)
Image.fromarray(np.dstack([a.clip(0,255),al*255]).astype(np.uint8)).save('../site/img/slice-'+NAME+'.webp',quality=80,method=5)
fl=a[60:h//2,w//4:w*3//4].reshape(-1,3); L=lambda c:(lambda f:.2126*f[...,0]+.7152*f[...,1]+.0722*f[...,2])(np.where(c/255<=.03928,c/255/12.92,((c/255+.055)/1.055)**2.4))
lo=np.percentile(L(fl),2); print('night text on darkest flesh',round((lo+.05)/(L(C('#121B14'))+.05),2),'cream on lightest',round((L(C('#FEF7F1'))+.05)/(np.percentile(L(fl),98)+.05),2))
