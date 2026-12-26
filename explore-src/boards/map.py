# printed map of central Abuja + a real shortest route, exported for the 3D scene
import json,math,cairocffi as C,networkx as nx
d=json.load(open('osm.json'))['elements']
LA,LO=9.0625,7.4850; kx=111320*math.cos(math.radians(LA)); ky=110574
W,H=4096,3072; mpp=3600/W   # metres per pixel
def P(g): return ((g['lon']-LO)*kx/mpp+W/2,H/2-(g['lat']-LA)*ky/mpp)
s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); h=lambda x:[int(x[i:i+2],16)/255 for i in(0,2,4)]
c.set_source_rgb(*h('EEF1EC')); c.paint(); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND)
def path(e):
    for i,g in enumerate(e['geometry']): (c.line_to if i else c.move_to)(*P(g))
def cls(e): return e['tags'].get('highway','')
for e in d:
    if e['tags'].get('leisure')=='park': path(e); c.set_source_rgb(*h('CFE2D6')); c.fill()
for e in d:
    if 'waterway' in e['tags']: path(e); c.set_source_rgb(*h('A9D3D6')); c.set_line_width(9); c.stroke()
wd=lambda t:34 if t in('motorway','trunk') else 26 if t=='primary' else 20 if t in('secondary','motorway_link','trunk_link') else 15 if 'link' in t or t=='tertiary' else 10
R=sorted([e for e in d if 'highway' in e['tags']],key=lambda e:wd(cls(e)))
for e in R: path(e); c.set_source_rgb(*h('8FA8A6')); c.set_line_width(wd(cls(e))+5); c.stroke()
for e in R: path(e); t=cls(e); c.set_source_rgb(*h('F6D9A8' if t in('motorway','trunk','motorway_link','trunk_link') else 'FFFFFF')); c.set_line_width(wd(t)); c.stroke()
# street names along the longest straight run
c.select_font_face('Geist'); done=[]
for e in sorted(d,key=lambda e:-len(e.get('geometry',[]))):
    n=e['tags'].get('name'); 
    if not n or 'highway' not in e['tags']: continue
    q=[P(g) for g in e['geometry']]
    for a,b in sorted(zip(q,q[1:]),key=lambda t:-math.dist(*t))[:1]:
        c.set_font_size(26 if wd(cls(e))>=20 else 21); w=c.text_extents(n)[2]
        m=((a[0]+b[0])/2,(a[1]+b[1])/2)
        if math.dist(q[0],q[-1])<w*.9 or any(n==k and math.dist(m,o)<1300 or math.dist(m,o)<130 for k,o in done): continue
        an=math.atan2(b[1]-a[1],b[0]-a[0]); an=an-math.pi if an>math.pi/2 else an+math.pi if an<-math.pi/2 else an
        c.save(); c.translate(*m); c.rotate(an); c.move_to(-w/2,8); c.text_path(n); c.set_source_rgb(*h('F6F8F5')); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgb(*h('2B4A4B')); c.fill(); c.restore(); done.append((n,m))
c.set_font_size(20); c.move_to(W-560,H-36); c.set_source_rgb(*h('4A6566')); c.show_text('Map data from OpenStreetMap contributors')
s.write_to_png('map.png')
G=nx.Graph()
for e in R:
    q=[tuple(round(v,1) for v in P(g)) for g in e['geometry']]
    pen=6 if wd(cls(e))>=34 or 'link' in cls(e) else 1
    for a,b in zip(q,q[1:]): G.add_edge(a,b,weight=math.dist(a,b)*pen)
G=G.subgraph(max(nx.connected_components(G),key=len))
near=lambda x,y:min(G.nodes,key=lambda n:math.dist(n,(x,y)))
r=nx.shortest_path(G,near(880,1310),near(2720,520),weight='weight')
json.dump({'route':r,'W':W,'H':H},open('route.json','w')); print(len(r),sum(math.dist(a,b) for a,b in zip(r,r[1:]))*mpp/1000,'km')
c.set_source_rgb(0,.5,.5); c.set_line_width(26); [ (c.line_to if i else c.move_to)(*p) for i,p in enumerate(r)]; c.stroke(); s.write_to_png('map-t.png')
