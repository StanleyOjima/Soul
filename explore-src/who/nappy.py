import re,subprocess,sys,json,os,io
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
Q={'founder':['designer','sketch','drawing','notebook writing','creative studio','whiteboard','planning'],
'owner':['business owner','shop owner','barista','tailor','store','florist','restaurant'],
'init':['presentation','speaker','conference','construction','engineer','architect','team'],
'partner':['handshake','businessmen','business meeting','suit','colleagues','coworkers walking']}
def get(u,o):
    if not os.path.exists(o) or os.path.getsize(o)<3000: subprocess.run(['curl','-sL','-m','40',u,'-o',o])
M={}
for g,qs in Q.items():
    ids=[]
    for q in qs:
        f=f'h/{g}-{q.replace(" ","_")}.html'; get('https://nappy.co/search/'+q.replace(' ','%20'),f)
        h=open(f,errors='ignore').read(); n=[]
        for t in re.findall(r'<img[^>]+>',h):
            m=re.search(r'images\.nappy\.co/photo/([\w-]+)\.(\w+)',t)
            if m and 'rounded-full' not in t and 'h-40' not in t and m[1] not in n: n.append(m[1]+'.'+m[2])
        print(g,q,len(n)); ids+= [x for x in n[:16] if x not in ids]
    M[g]=ids[:80]
json.dump(M,open('ids.json','w'))
allx=sorted({x for v in M.values() for x in v})
with T(8) as e: list(e.map(lambda x:get(f'https://images.nappy.co/photo/{x}?width=400',x),allx))
for g,ids in M.items():
    o=Image.new('RGB',(2000,((len(ids)+9)//10)*215),'#222'); d=ImageDraw.Draw(o)
    for i,x in enumerate(ids):
        try: im=Image.open(x).convert('RGB')
        except Exception: continue
        im.thumbnail((195,195)); o.paste(im,(i%10*200,i//10*215+14)); d.text((i%10*200,i//10*215+1),str(i),fill='white')
    o.save(f'sheet-{g}.jpg',quality=85)
