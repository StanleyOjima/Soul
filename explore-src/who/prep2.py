from PIL import Image
I='/home/claude/soul/assets/img/'; P='/home/claude/cs/tp/ph/'
def c(f,x0,y0,x1,y1,w,out):
    im=Image.open(f).convert('RGB');W,H=im.size;im=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)));im.resize((w,round(w*im.height/im.width)),Image.LANCZOS).save(I+out,quality=84,method=6);print(out,im.size)
c(I+'cs-rl-bike.webp',.14,.07,.86,.97,1200,'wk-1.webp'); c(I+'cs-rl-keys.webp',.515,0,1,.92,900,'wk-1t.webp')
c(I+'work-vc-mock.webp',.13,.08,.9,.98,1200,'wk-2.webp'); c(I+'work-vc-mock.webp',.215,0,.8,1,900,'wk-2t.webp')
c(I+'cs-pa-tee.webp',0,0,1,.93,1200,'wk-3.webp'); c(I+'cs-pa-tee.webp',.24,0,.8,.96,900,'wk-3t.webp')
c(P+'rz-hero-showroom-1600.webp',.02,.12,.98,1,1200,'wk-4.webp'); c(P+'rz-hero-showroom-1600.webp',.27,.12,.82,1,900,'wk-4t.webp')
