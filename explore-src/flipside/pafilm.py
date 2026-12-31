import cv2,numpy as np,subprocess as sp,sys
S='/home/claude/soul/assets/video/'; H=cv2.imread('/home/claude/fs/sphere.png'); ih,iw=H.shape[:2]; sm=lambda t:t*t*(3-2*t); FL='flags=accurate_rnd+full_chroma_int+full_chroma_inp'
for v,(W,Hh,br) in {'home-pa3':(1440,990,'800k'),'home-pa3-m':(960,660,'420k'),'home-pa3-t':(1320,1240,'720k')}.items():
    o=v.replace('pa3','pa5')
    F=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',S+v+'.mp4','-frames:v','62','-vf',f'scale=in_color_matrix=bt709:in_range=tv:{FL},format=bgr24','-f','rawvideo','-'],stdout=sp.PIPE).stdout,np.uint8).reshape(-1,Hh,W,3)
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{Hh}','-r','24','-i','-','-vf',f'scale=out_color_matrix=bt709:out_range=tv:{FL},format=yuv420p','-f','rawvideo','open.yuv'],stdin=sp.PIPE)
    ar=W/Hh; ch=ih if iw/ih>ar else iw/ar; s0=Hh/ch; small=cv2.resize(H,None,fx=s0*1.05,fy=s0*1.05,interpolation=cv2.INTER_AREA) if s0*1.05<1 else H; k0=small.shape[1]/iw
    bg=int(np.median(F[58])); print(v,'bg',np.median(F[58],axis=(0,1)))
    for n in range(62):
        s=s0*(1+.045*n/62)/k0; g=cv2.warpAffine(small,np.float32([[s,0,W/2-small.shape[1]/2*s],[0,s,Hh/2-small.shape[0]/2*s]]),(W,Hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        a=sm(min(1,max(0,(n-47)/10)))
        if a>0: g=cv2.addWeighted(cv2.GaussianBlur(g,(0,0),.01+a*7*W/1440),1-a,np.full_like(g,bg),a,0)
        if n>57: k=(n-57)/5; g=cv2.addWeighted(g,1-k,F[n],k,0)
        e.stdin.write(g.tobytes())
    e.stdin.close(); e.wait()
    base=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{Hh}','-r','24','-i','open.yuv','-i',S+v+'.mp4','-filter_complex','[1:v]trim=start_frame=62,setpts=PTS-STARTPTS[b];[0:v]setpts=PTS-STARTPTS[a];[a][b]concat=n=2:v=1[o]','-map','[o]','-r','24','-c:v','libx264','-preset','veryfast','-b:v',br,'-profile:v','high','-g','48','-pix_fmt','yuv420p']
    for ps,out in((1,['-f','null','-']),(2,['-movflags','+faststart',o+'.mp4'])): sp.run(base+['-pass',str(ps),'-passlogfile',o]+out,check=True)
