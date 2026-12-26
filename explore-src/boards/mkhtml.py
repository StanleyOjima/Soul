from PIL import Image
import base64,io
p='/mnt/user-data/outputs/html/Relay and NewCo - brand boards.html'; h=open(p).read()
A={'r':['The track as a stepped 3D form','A folded paper map of Abuja with the route as a cord between pins','The Relay logo as three giant batons','Parcels going round the track','Three app screens: sending a first parcel, two deliveries on the way, and the battery and bike checks','Six steps as one long baton'],'n':['One lit bar in a field of bars','Equipment in a warehouse doorway at dawn','The NewCo Solutions sign in sunlight','Bars standing up one by one','The five supply areas on the NewCo website','Five answers rising like steps']}
def u(k,i):
    im=Image.open(f'out/{k}{i}.png').convert('RGB'); im.save(f'web/{k}{i}.jpg',quality=93); im=im.resize((1800,1012),Image.LANCZOS); b=io.BytesIO(); im.save(b,'webp',quality=88); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
for k,n in(('r','Relay'),('n','NewCo Solutions')):
    g=''.join(f'<img src="{u(k,i+1)}" alt="{n}: {A[k][i]}" width="1800" height="1012">' for i in range(6)); a=h.index(f'<main id="{k}">'); b=h.index('</main>',a); h=h[:a]+f'<main id="{k}">'+g+h[b:]
open(p,'w').write(h)
