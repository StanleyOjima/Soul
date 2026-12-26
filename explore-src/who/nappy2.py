import re,json,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
src=open('/home/claude/cs/who/nappy.py').read(); exec(src[src.index('def get'):src.index('M={}')].replace('subprocess.','__import__("subprocess").'))
Q={'founder':['idea','whiteboard','writing','thinking','desk','office','creative','student','notes','artist','studio','startup'],
'owner':['entrepreneur','small business','coffee shop','cafe','chef','kitchen','bakery','hair salon','barber','boutique','fashion designer','market','bar','apron','ceo'],
'init':['boardroom','meeting','podcast','stage','microphone','speech','builder','worker','doctor','teacher','team work','collaboration','leader'],
'partner':['two men talking','friends talking','conversation','business women','businesswoman','business man','professional','coffee meeting','walking city','partners','tech','work']}
seen=[]
def h(im): 
    g=im.convert('L').resize((16,16)); p=list(g.getdata()); return p
for g,qs in Q.items():
    def srch(q):
        f=f'h/{g}-{q.replace(" ","_")}.html'; get('https://nappy.co/search/'+q.replace(' ','%20'),f); H=open(f,errors='ignore').read(); n=[]
        for t in re.findall(r'<img[^>]+>',H):
            m=re.search(r'images\.nappy\.co/photo/([\w-]+)\.(\w+)',t)
            if m and 'rounded-full' not in t and 'h-40' not in t and m[0].split('/')[-1] not in n: n.append(m[0].split('/')[-1])
        return n
    with T(4) as e: L=list(e.map(srch,qs))
    ids=[]; [ids.append(x) for n in L for x in n if x not in ids]
    with T(10) as e: list(e.map(lambda x:get(f'https://images.nappy.co/photo/{x}?width=400',x),ids))
    keep=[]
    for x in ids:
        try: im=Image.open(x).convert('RGB')
        except Exception: continue
        k=h(im)
        if any(sum(abs(a-b) for a,b in zip(k,s))<256*7 for s in seen): continue
        seen.append(k); keep.append(x)
    json.dump(keep,open(f'k-{g}.json','w')); print(g,len(ids),len(keep))
    keep=keep[:140]
    o=Image.new('RGB',(2000,((len(keep)+11)//12)*172),'#222'); d=ImageDraw.Draw(o)
    for i,x in enumerate(keep):
        im=Image.open(x).convert('RGB'); im.thumbnail((163,158)); o.paste(im,(i%12*166,i//12*172+12)); d.text((i%12*166,i//12*172),str(i),fill='white')
    o.save(f's2-{g}.jpg',quality=86)
