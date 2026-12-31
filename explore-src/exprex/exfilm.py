import cv2,numpy as np,subprocess as sp,sys
V='/home/claude/soul/assets/video/'; P0=cv2.imread('lift-card.png'); P1=cv2.imread('lift-shut.png'); sm=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t))); io=lambda t:(lambda t:4*t**3 if t<.5 else 1-(-2*t+2)**3/2)(min(1,max(0,t)))
CX,OP,YB=1080,842,1588; YT=509; SX0,SX1,SY0,SY1=531.4,1628.6,636,1321.7
def doors(k):   # 0 shut, 1 open; both renders share one camera, so a door only moves sideways
    if k>=1: return P0
    if k<=0: return P1
    o=cv2.addWeighted(P1,1-k,P0,k,0); s=int(round(k*OP)); 
    for a,b in((YT,YB),(YB,2029)):
        o[a:b,CX-OP:CX+OP]=P0[a:b,CX-OP:CX+OP]; o[a:b,CX-OP:CX-s]=P1[a:b,CX-OP+s:CX]; o[a:b,CX+s:CX+OP]=P1[a:b,CX:CX+OP-s]
    return o
def rd(f,W,H,a,b,sp_=1):
    F=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f'fr/{f}.mp4','-vf',f'trim={a}:{b},setpts=(PTS-STARTPTS)/{sp_},fps=24,scale={W}:{H}:flags=lanczos,format=bgr24','-f','rawvideo','-'],stdout=sp.PIPE).stdout,np.uint8); return F.reshape(-1,H,W,3)
def build(name,src,W,H,out2=None):
    ch=round(2160*H/W); y0=max(0,min(2029-ch,1030-ch//2)); k0=W/2160
    def view(im,cx,cy,z): M=np.float32([[k0*z,0,W/2-cx*k0*z],[0,k0*z,H/2-cy*k0*z]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k0*z<.9 else cv2.INTER_LINEAR)
    c0=(1080,y0+ch/2); c1=((SX0+SX1)/2,(SY0+SY1)/2); z1=max(W/((SX1-SX0)*k0),H/((SY1-SY0)*k0))*1.012
    hero=rd(f'{src}-hero',W,H,.4,7.2); seq=[]
    N=36
    for n in range(10): seq.append(view(P0,*c0,1))
    for n in range(N):
        t=io(n/(N-1)); z=np.exp(np.log(z1)*t); w=(1-1/z)/(1-1/z1); f=view(P0,c0[0]+(c1[0]-c0[0])*w,c0[1]+(c1[1]-c0[1])*w,z); a=sm((n-(N-13))/12)
        seq.append(cv2.addWeighted(f,1-a,hero[0],a,0) if a>0 else f)
    segs=[hero[1:],rd(f'{src}-prod',W,H,.2,2.5),rd(f'{src}-fac',W,H,0,6,1.12),rd(f'{src}-proc',W,H,1.0,4.2),rd(f'{src}-quote',W,H,0,1.25)]
    sh=[view(P1,*c0,1)]*8; segs.append(np.array(sh+[view(doors(io(n/27)),*c0,1) for n in range(28)]+[view(P0,*c0,1)]*8))
    X=8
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
    build('home-ex','A',1440,990,('home-ex-m',960,660)); build('home-ex-t','T',1320,1240)
