import cv2,numpy as np
from PIL import Image
K=2600/2353
def put(ph,scr,quad,rad,add,skin):
    p=cv2.imread(ph).astype('float32'); s=cv2.imread(scr) if scr.endswith('png') else cv2.cvtColor(np.array(Image.open(scr).convert('RGB')),cv2.COLOR_RGB2BGR)
    h,w=s.shape[:2]; m=np.zeros((h,w),'uint8'); r=int(rad*w); cv2.rectangle(m,(r,0),(w-r,h),255,-1); cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for x in(r,w-r-1):
        for y in(r,h-r-1): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    Q=np.float32(quad)*K; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),Q); H,W=p.shape[:2]
    sw=cv2.warpPerspective(cv2.GaussianBlur(s,(0,0),.9),M,(W,H),flags=cv2.INTER_AREA).astype('float32'); mm=cv2.warpPerspective(m,M,(W,H),flags=cv2.INTER_AREA).astype('float32')/255
    if skin:
        B,G,R=cv2.split(cv2.GaussianBlur(p,(0,0),2)); k=((R>G*1.22)&(R>62)).astype('uint8')*255; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((41,41),'uint8')); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((15,15),'uint8')); z=np.zeros_like(k); z[int(1150*K):,int(1590*K):]=1; z[:int(520*K),:int(1062*K)]=1; k=k*z; mm*=1-cv2.GaussianBlur(k,(0,0),2).astype('float32')/255
    mm=mm[...,None]; return p*(1-mm)+(sw*.94+p*add)*mm
def grade(a,gain,tint,sat,vig,cx=.5,cy=.5):
    H,W=a.shape[:2]; a=a/255; g=a.mean(2,keepdims=True); a=g+(a-g)*sat; a=np.clip(a,0,None)*gain; a=a*np.float32(tint)[None,None]
    y,x=np.mgrid[0:H,0:W]; d=((x/W-cx)/.75)**2+((y/H-cy)/.75)**2; a=a*(1-vig*np.clip(d,0,1.2))[...,None]
    n=np.random.default_rng(1).normal(0,.012,(H//2+1,W//2+1)).astype('float32'); a=a+cv2.resize(n,(W,H))[...,None]
    a=np.clip(a,0,1); return (a*a*(3-2*a)*.35+a*.65)*255
def save(a,box,o): 
    x,y,w=box; h=round(w*9/16); cv2.imwrite(o,cv2.resize(a[y:y+h,x:x+w],(2400,1350),interpolation=cv2.INTER_AREA).clip(0,255),[1,93])
I='/home/claude/soul/assets/img/cs-rl-'
a=put('ph-phone.jpg',I+'sc1-03.webp',[(961,482),(1368,318),(1803,1256),(1427,1472)],.11,.10,True); np.save('/tmp/a.npy',a)
p=cv2.imread('ph-phone.jpg').astype('float32'); d=grade(a,.80,(1.0,.97,.95),.85,.55,.58,.5); save(d,(0,200,2600),'rl5.jpg')
b=put('ph-laptop.jpg','nc-home.png',[(477,163),(1512,179),(1476,838),(521,786)],.004,.05,False)
x0,y0,x1,y1=[int(v*K) for v in(1735,912,1892,954)]; b[y0:y1,x0:x1]=cv2.GaussianBlur(np.repeat(b[y0:y1,x0-12:x0-8].mean(1,keepdims=True),x1-x0,1),(0,0),1)
save(grade(b,.86,(.96,.98,.97),.8,.55,.42,.42),(0,60,2600),'nc5.jpg')
save(grade(cv2.imread('ph-street2.jpg').astype('float32'),.62,(1.0,.98,.80),.85,.45,.55,.45),(0,120,2600),'rl2.jpg')
w=cv2.imread('ph-write.jpg').astype('float32'); save(grade(w,.50,(.93,.98,.95),.95,.5,.4,.45),(0,40,2140),'nc2.jpg')
