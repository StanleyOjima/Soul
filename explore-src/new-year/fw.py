import numpy as np,json,cv2,sys
from scipy.ndimage import gaussian_filter as G
rng=np.random.default_rng(7); S=float(sys.argv[1]); W,H=int(1080*S),int(1350*S)
C=np.array(json.load(open('mark.json')),float); cx,cy=(C[:,0].min()+C[:,0].max())/2,(C[:,1].min()+C[:,1].max())/2; P=(C-[cx,cy])/11.5   # -1..1
th=np.arctan2(P[:,1],P[:,0]); X0,Y0,R=540*S,455*S,372*S
buf=np.zeros((H,W,3),np.float32)
def splat(x,y,w,c):
    xi=np.floor(x).astype(int); yi=np.floor(y).astype(int); fx,fy=x-xi,y-yi
    for dx,dy,ww in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
        a,b=xi+dx,yi+dy; ok=(a>=0)&(a<W)&(b>=0)&(b<H)
        for k in range(3): np.add.at(buf[...,k],(b[ok],a[ok]),(w*ww*c[...,k])[ok] if np.ndim(c)>1 else (w*ww)[ok]*c[k])
# local direction of each blade from its neighbours
D=np.zeros_like(P)
for i,p in enumerate(P):
    d=P-p; n=d[np.hypot(*d.T)<.26]; u,s,v=np.linalg.svd(n-n.mean(0)); t=v[0]; D[i]=t*np.sign(t@p if abs(t@p)>1e-3 else 1)
lime=np.array([.50,1.0,.08]); hot=np.array([.88,1.0,.55]); gold=np.array([1.0,.86,.42])
N=int(9000); i=rng.integers(0,len(P),N); q=P[i]+rng.uniform(-.043,.043,(N,2)); L=rng.gamma(2.4,.034,N)+.02; r=np.hypot(*q.T); m=int(26*S)
t=np.linspace(0,1,m)[None]; x=X0+R*(q[:,:1]-D[i][:,:1]*L[:,None]*(1-t)); y=Y0+R*(q[:,1:]-D[i][:,1:]*L[:,None]*(1-t)+.012*t**2)
w=(t**2.4)*rng.lognormal(-1.0,.85,N)[:,None]; mix=np.clip(t**3*1.1,0,1)[...,None]*rng.uniform(.3,1,N)[:,None,None]; col=lime*(1-mix)+hot*mix
splat(x.ravel(),y.ravel(),w.ravel()*S*.9,col.reshape(-1,3))
# bright heads
n=1500; i2=rng.integers(0,len(P),n); q2=P[i2]+rng.uniform(-.045,.045,(n,2)); hd=np.zeros((H,W,3),np.float32); b0=buf; buf=hd
splat(X0+R*q2[:,0],Y0+R*q2[:,1],rng.lognormal(.1,.9,n)*1.5*S*S,hot); hd=G(buf,(1.0*S,1.0*S,0)); buf=b0+hd
# thin spokes from the centre that become the blades, and strays past the edge
n=520; a=rng.uniform(0,2*np.pi,n); e=rng.uniform(.75,1.34,n); m=int(300*S); t=np.linspace(0,1,m)[None]; rr=e[:,None]*t**.8; aa=a[:,None]+.75*rr
x=X0+R*rr*np.cos(aa); y=Y0+R*(rr*np.sin(aa)+.10*rr**2); w=(np.clip(t-.12,0,1)**1.3)*rng.lognormal(-2.3,.8,n)[:,None]*(rng.random((n,m))>.35); splat(x.ravel(),y.ravel(),w.ravel()*S,np.array([.75,1,.4]))
n=900; a=rng.uniform(0,2*np.pi,n); e=rng.uniform(.98,1.42,n); splat(X0+R*e*np.cos(a),Y0+R*(e*np.sin(a)+.14*e*e),rng.lognormal(-.4,1,n)*2.0*S,gold)
# the climb
hz=int(1010*S); n=int(2600*S); t=rng.random(n)**.8; yy=hz-(hz-Y0)*t; xx=X0-46*S*(1-t)**1.6+rng.normal(0,1.6*S,n)*(1.6-t); splat(xx,yy,rng.lognormal(-1.3,.6,n)*np.clip(1-t*1.25,0,1)*S,gold)
# smoke
def noise(o):
    f=np.zeros((H,W),np.float32)
    for k in range(6):
        s=2**k; g=rng.random((int(5*s*1.25)+3,int(5*s)+3)).astype(np.float32); f+=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)/2**(k*.9)
    return (f-f.min())/(f.max()-f.min())
yy,xx=np.mgrid[0:H,0:W]; rd=np.hypot(xx-X0-40*S,(yy-Y0-20*S))/R; sm=np.clip(noise(0)-.42,0,1)*2.2*np.exp(-(rd/.95)**2.4)
bl=sum(G(buf,(s*S,s*S,0))*k for s,k in((2.2,.35),(8,.35),(30,.30),(110,.15)))
sky=np.zeros_like(buf); v=np.clip(yy/hz,0,1)[...,None]; sky+=np.array([.003,.006,.004])*(1-v)+np.array([.010,.021,.011])*v**2
st=np.zeros((H,W),np.float32); 
im=sky+buf*1.0+bl+sm[...,None]*np.array([.40,.62,.24])*(.012+.30*G(buf.mean(2),60*S)[...,None]*6)
# a long low shore with a few lights
rows=np.zeros(W); xk=0
while xk<W:
    ww=int(rng.uniform(14,70)*S); hh=rng.choice([rng.uniform(4,14),rng.uniform(10,30),rng.uniform(20,54)],p=[.5,.36,.14])*S; rows[xk:xk+ww]=hh; xk+=ww
city=(yy>hz-rows[None])&(yy<=hz); im[city]=np.array([.004,.006,.004]); lights=np.zeros_like(im); buf2=buf; buf=lights
n=520; lx=rng.uniform(0,W,n); ly=hz-rng.random(n)*rows[np.minimum(lx.astype(int),W-1)]*.92-1; splat(lx,ly,rng.lognormal(-.5,.8,n)*1.5*S*S,np.array([1,.82,.5])); lights=G(buf,(.8*S,.8*S,0))+G(buf,(5*S,5*S,0))*.8; im+=lights
# water
wh=H-hz; rf=im[max(0,hz-int(wh*2.9)):hz][::-1]; rf=cv2.resize(rf,(W,wh),interpolation=cv2.INTER_AREA); rf=G(rf,(9*S,1.5*S,0)); d=np.arange(wh)/wh
rip=noise(1)[:wh]; g1=cv2.resize(rng.random((150,26)).astype(np.float32),(W,wh),interpolation=cv2.INTER_CUBIC); g2=cv2.resize(rng.random((70,12)).astype(np.float32),(W,wh),interpolation=cv2.INTER_CUBIC); wv=(g1-.5)*.6+(g2-.5)
mx=(np.arange(W)[None]+wv*(12+70*d[:,None])*S).astype(np.float32); my=(np.arange(wh)[:,None]+(g1-.5)*22*S*(.3+d[:,None])).astype(np.float32); rf=cv2.remap(rf.astype(np.float32),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
im[hz:]=rf*(.85*(1-.45*d)[:,None,None])*(.55+.9*np.clip(wv+.5,0,1.2))[...,None]+np.array([.004,.008,.005])
l_=im.max(2,keepdims=True); im=im*(1-np.exp(-l_*1.5))/np.maximum(l_,1e-6); im+=np.clip(l_-2.2,0,4)*.07; o=im; o=np.clip(o,0,1)**(1/2.2); o+=rng.normal(0,.006,(H,W,1)); cv2.imwrite('fw.png',(np.clip(o,0,1)[...,::-1]*255).astype(np.uint8))
