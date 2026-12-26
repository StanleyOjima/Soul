from PIL import Image
for s,n in(('d',820),('m',390)):
    a=[Image.open(f'/home/claude/cs/who/e{k}{s}.png').convert('RGB') for k in(1,2,3)];a=[x.resize((n,x.height*n//x.width)) for x in a]
    o=Image.new('RGB',((n,sum(x.height+10 for x in a)) if s=='d' else (1190,max(x.height for x in a))),'#888');y=0
    for i,x in enumerate(a): o.paste(x,(0,y) if s=='d' else (i*400,0));y+=x.height+10
    o.save(f'/home/claude/cs/who/{s.upper()}.jpg',quality=90)
