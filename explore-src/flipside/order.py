import re
R='/home/claude/soul/'
s=open(R+'index.html').read()
i=s.index('<article class="proj proj-wip" id="p-xtra"'); j=s.index('</article>',i)+10; k=s.index('<article class="proj" style="--i:7;'); l=s.index('</article>',k)+10
x=s[i:j].replace('--i:6','--i:7').replace('p-idx">07','p-idx">08'); f=s[k:l].replace('--i:7','--i:6').replace('p-idx">08','p-idx">07'); s=s[:i]+f+s[j:k]+x+s[l:]; open(R+'index.html','w').write(s)
w=open(R+'work.html').read(); i=w.index('<article id="xtra'); j=w.index('</article>',i)+10; k=w.index('<article id="flipside"'); l=w.index('</article>',k)+10
w=w[:i]+w[k:l].replace('wk-idx">08','wk-idx">07')+w[j:k]+w[i:j].replace('wk-idx">07','wk-idx">08')+w[l:]
li=re.findall(r'<li><a href="#(?:xtra[^"]*|flipside)">.*?</li>',w); print(li); a,b=li; w=w.replace(a,'@@').replace(b,a.replace('<span>07','<span>08')).replace('@@',b.replace('<span>08','<span>07')); open(R+'work.html','w').write(w)
print(re.findall(r'<article id="([^"]*)".*?wk-idx">(\d\d)',w,re.S))
# next links: spaces -> flipside -> xtra -> pacta
def card(f):
    h=open(R+f).read(); m=re.search(r'<a class="v-card".*?</a>',h,re.S); return h,m[0]
S,F,X=[card('case-%s.html'%n) for n in('spaces','flipside','xtra-power')]
for (h,c),n,new in((S,'spaces',X[1]),(F,'flipside',S[1]),(X,'xtra-power',F[1])): open(R+f'case-{n}.html','w').write(h.replace(c,new))
m=open(R+'sitemap.xml').read(); L=[q for q in m.split('\n')]; a=next(n for n,q in enumerate(L) if 'xtra-power' in q); b=next(n for n,q in enumerate(L) if 'flipside' in q); L[a],L[b]=L[b],L[a]; open(R+'sitemap.xml','w').write('\n'.join(L))
