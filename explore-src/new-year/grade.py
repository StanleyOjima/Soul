import cv2,numpy as np,sys
k=sys.argv[1]; a=cv2.imread(k+'.png')[:,:,:3].astype(np.float32)/255; H,W=a.shape[:2]; s=W/1080
if k=='tower':
    a*=np.array([1.10,1.0,.86],np.float32)
    lum=a.max(2); lit=np.clip((a[...,1]-.55)/.3,0,1)*np.clip((a[...,1]-a[...,0]-.08)/.2,0,1); g=a*lit[...,None]; bl=sum(cv2.GaussianBlur(g,(0,0),r*s)*w for r,w in((5,.28),(20,.30),(70,.42))); a=1-(1-a)*(1-np.clip(bl,0,1)); y=np.linspace(0,1,H)[:,None,None]; a=a*(1-.55*np.clip((y-.74)/.2,0,1))
else:
    h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); gr=np.clip((h[...,1]-.28)/.2,0,1)*((h[...,0]>60)&(h[...,0]<130)); gr=cv2.GaussianBlur(gr.astype(np.float32),(0,0),.8*s); h2=h.copy(); h2[...,0]=h[...,0]*.35+82*.65-1; h2[...,1]=np.clip(h[...,1]*.86,0,1); h2[...,2]=np.clip(h[...,2]*1.0,0,1)**.68; b=cv2.cvtColor(h2,cv2.COLOR_HSV2BGR); a=a*(1-gr[...,None])+b*gr[...,None]
a+=np.random.default_rng(1).normal(0,.008,(H,W,1)); cv2.imwrite(k+'g.png',(a.clip(0,1)*255).astype(np.uint8))
