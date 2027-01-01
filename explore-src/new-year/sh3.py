from PIL import Image
c=Image.new('RGB',(1690,1050),'#777')
for i,k in enumerate(['tower','field']): c.paste(Image.open(k+'g.png').convert('RGB').resize((840,1050)),(i*850,0))
c.save('/tmp/n.jpg',quality=92)
