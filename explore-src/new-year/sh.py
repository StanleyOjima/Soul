from PIL import Image
c=Image.new('RGB',(2000,625),'#777')
for i,k in enumerate(['fw','light','crane','switch']): c.paste(Image.open(k+'.png').convert('RGB').resize((490,612)),(i*500,6))
c.save('/tmp/n.jpg',quality=92)
