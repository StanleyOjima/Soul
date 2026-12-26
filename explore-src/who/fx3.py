exec(open('/home/claude/cs/who/fx2.py').read().split("o=np.vstack")[0])
# colour + clean black-and-white versions, same framing and same retouched laptop
for i,p in enumerate(P,1):
    im=Image.open(I+p+'.webp').convert('RGB').resize((1440,960),Image.LANCZOS); a=np.array(im); 
    if i==2:
        k=np.zeros(a.shape[:2],'uint8')
        for x,y,rx,ry in((437,687,66,62),(425,795,56,52),(648,626,76,36),(642,742,40,40),(543,719,30,32)): cv2.ellipse(k,(x,y),(rx,ry),0,0,360,255,-1)
        g=cv2.inpaint(a,k,5,cv2.INPAINT_TELEA); w=cv2.GaussianBlur(k,(0,0),3)[...,None]/255.; a=(g*(1-w)+cv2.GaussianBlur(g,(0,0),7)*w).astype('uint8')
    Image.fromarray(a).save(I+f'wc-{i}.webp',quality=84,method=6)
    l=lum(a.astype(float)); Image.fromarray(bw(l**(.82 if i>2 else 1.05)*.94).clip(0,255).astype('uint8')).save(I+f'wb-{i}.webp',quality=84,method=6)
