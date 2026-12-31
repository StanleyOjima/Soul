import cv2,numpy as np,subprocess as sp,sys
V='/home/claude/soul/assets/video/';
import json
sm=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t))); io=lambda t:(lambda t:4*t**3 if t<.5 else 1-(-2*t+2)**3/2)(min(1,max(0,t)))
Q=json.load(open('quads.json'))
def rd(f,W,H,a,b,sp_=1):
    F=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f'fr/{f}.mp4','-vf',f'trim={a}:{b},setpts=(PTS-STARTPTS)/{sp_},fps=24,scale={W}:{H}:flags=lanczos,format=bgr24','-f','rawvideo','-'],stdout=sp.PIPE).stdout,np.uint8); return F.reshape(-1,H,W,3)

def build(name,src,W,H,base,out2=None):
    P=cv2.imread(f'n-{base}.png'); PH,PW=P.shape[:2]; q=np.float32(Q[base][0]); mg=cv2.resize(cv2.imread(f'm-{base}.png'),(PW,PH),interpolation=cv2.INTER_CUBIC).astype(np.int16); mask=((np.minimum(mg[...,0],mg[...,2])-mg[...,1])>60).astype(np.uint8)*255; mask=cv2.GaussianBlur(cv2.erode(mask,np.ones((3,3),np.uint8)),(0,0),1).astype(np.float32)[...,None]/255
    AR=W/H; cw=min(PW,PH*AR); ch=cw/AR; k0=W/cw; cx0=PW/2; cy0=min(max(ch/2,PH*(.47 if base=='d' else .49)),PH-ch/2); c0=(cx0,cy0)
    x0,x1,y0,y1=q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max(); c1=((x0+x1)/2,(y0+y1)/2); z1=max(W/((x1-x0)*k0),H/((y1-y0)*k0))*1.03
    def view(im,t): z=np.exp(np.log(z1)*t); w=(1-1/z)/(1-1/z1); cx=c0[0]+(c1[0]-c0[0])*w; cy=c0[1]+(c1[1]-c0[1])*w; s=k0*z; M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]]); im_=im; return cv2.warpAffine(im_,M,(W,H),flags=cv2.INTER_LINEAR if s>.7 else cv2.INTER_AREA)
    def inside(fr): h,w=fr.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q+(q-q.mean(0))*.004); g=cv2.warpPerspective(fr,M,(PW,PH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return (P*(1-mask)+g*mask).astype(np.uint8)
    # small copy for smooth wide views
    hero=rd(f'{src}-hero',W,H,.4,7.0); seq=[view(P,0)]*12; N=36
    for n in range(N):
        t=io(n/(N-1)); f_=view(P,t); a=sm((n-(N-12))/11); seq.append(cv2.addWeighted(f_,1-a,hero[0],a,0) if a>0 else f_)
    segs=[hero[1:],rd(f'{src}-prod',W,H,.6,3.0,1.1),rd(f'{src}-fac',W,H,0,6,1.15),rd(f'{src}-trust',W,H,.5,4.2,1.35),rd(f'{src}-proc',W,H,1.0,5.4,1.15),rd(f'{src}-quote',W,H,.3,4.0,1.1)]
    L=rd('L-quote',1600,920,4.0,5.4); B=[inside(L[min(len(L)-1,n)]) for n in (0,len(L)-1)]; back=[]; M_=40
    for n in range(M_+14):
        t=1-io(n/(M_-1)); c=sm((n-(M_-10))/16); im=B[1] if c<=0 else cv2.addWeighted(B[1],1-c,P,c,0); back.append(view(im,t))
    segs.append(np.array(back+[view(P,0)]*8)); X=8
    for i,s in enumerate(segs):
        s=list(s)
        if i:
            for j in range(X): a=sm((j+1)/(X+1)); seq[-X+j]=cv2.addWeighted(seq[-X+j],1-a,s[j],a,0)
            s=s[X:]
        seq+=s
    print(name,len(seq)/24)
    outs=[(V+name+'.mp4',W,H,'28')]+([(V+out2[0]+'.mp4',out2[1],out2[2],'28')] if out2 else [])
    for f,w,h,q in outs:
        e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-vf',f'scale={w}:{h}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf',q,'-profile:v','high','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',f],stdin=sp.PIPE)
        for s in seq: e.stdin.write(np.ascontiguousarray(s).tobytes())
        e.stdin.close(); e.wait()
if __name__=='__main__':
    build('home-ex','A',1440,990,'b',('home-ex-m',960,660)); build('home-ex-t','T',1320,1240,'d')
