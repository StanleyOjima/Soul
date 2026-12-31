import sys,subprocess as sp,time,json
from playwright.sync_api import sync_playwright as P
name,w,h,d=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); only=sys.argv[5].split(',') if len(sys.argv)>5 else None; mob=w<700
FPS=24; sm=lambda t:t*t*(3-2*t)
AN="(ms)=>{document.getAnimations().forEach(a=>{try{if(a.__t===undefined){a.__t=Number(a.currentTime)||0;a.pause()}const e=Number(a.effect.getComputedTiming().endTime);a.__t+=ms;if(isFinite(e)&&a.__t>=e)a.finish();else a.currentTime=a.__t}catch(_){}})}"
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,is_mobile=mob,has_touch=mob); g=c.new_page(); g.clock.install()
    g.goto('file:///home/claude/cs/ex/site.html'); 
    for _ in range(40): g.clock.run_for(100); time.sleep(.05)
    top=lambda i:g.evaluate(f'Math.round(document.getElementById("{i}").getBoundingClientRect().top+scrollY)'); ht=lambda i:g.evaluate(f'document.getElementById("{i}").offsetHeight')
    T={i:top(i) for i in('hero','products','facilities','trust','process','services','quote')}; HH={i:ht(i) for i in T}
    S={'hero':([(0,0),(.9,0),(6.6,T['products']-h*1.02),(7.2,T['products']-h*1.02)]),
       'prod':([(0,T['products']+(h*.03 if mob else h*.0)),(5.4,T['products']+(h*.03 if mob else h*.0))]),
       'trust':([(0,T['trust']-h*.12),(.6,T['trust']),(4.8,T['trust']+HH['trust']-h),(5.4,T['trust']+HH['trust']-h)]),
       'serv':([(0,T['services']-h*.25),(1.4,T['services']),(4.2,T['services']+max(0,HH['services']-h)),(4.8,T['services']+max(0,HH['services']-h))]),
       'fac':([(0,T['facilities']),(.5,T['facilities']),(5.4,T['facilities']+HH['facilities']-2*h-4),(6,T['facilities']+HH['facilities']-2*h-4)]),
       'proc':([(0,T['process']-h*1.0),(1.1,T['process']),(6.6,T['process'])]),
       'quote':([(0,T['quote']+2),(1.0,T['quote']+2),(4.4,T['quote']+HH['quote']-h-2),(5.4,T['quote']+HH['quote']-h-2)])}
    go=lambda y:g.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})')
    for k,v in S.items():
        if only and k not in only: continue
        cur=g.evaluate('scrollY'); 
        for i in range(1,13): go(cur+(max(0,v[0][1]-h*(1.5 if k=='proc' else 0))-cur)*i/12); g.clock.run_for(60); time.sleep(.05)
        go(v[0][1]); 
        for _ in range(1 if k=='proc' else 25): g.clock.run_for(80); time.sleep(.04)
        ff=sp.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2',f'fr/{name}-{k}.mp4'],stdin=sp.PIPE); N=round(v[-1][0]*FPS)
        if k=='prod' and not mob: pass
        for n in range(N):
            t=n/FPS
            for (a,ya),(e,ye) in zip(v,v[1:]):
                if a<=t<=e: y=ya+(ye-ya)*(sm((t-a)/(e-a)) if e>a else 0); break
            go(y)
            if k=='prod': u=sm(min(1,max(0,(t-.7)/1.5)))+sm(min(1,max(0,(t-3)/1.5))); g.evaluate('u=>{const l=document.getElementById("rl");l.style.scrollSnapType="none";l.style.scrollBehavior="auto";l.scrollLeft=u*(l.children[1].offsetLeft-l.children[0].offsetLeft)*(innerWidth<700?1:1.5)}',u)
            g.clock.run_for(42); g.evaluate(AN,41.67); ff.stdin.write(g.screenshot(type='jpeg',quality=94))
        ff.stdin.close(); ff.wait(); print(name,k,N,flush=True)
