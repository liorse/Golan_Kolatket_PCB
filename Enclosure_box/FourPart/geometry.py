from pathlib import Path
import cadquery as cq,numpy as np,json,base64
from itertools import combinations
out=Path(__file__).resolve().parent
src=out.parent
solids=cq.importers.importStep(str(src/'ThreePart/Unlettered/Peeling-3-part.step')).val().Solids()
base,hood,back=sorted(solids,key=lambda b:b.Volume(),reverse=True)
def B(x,y,z,X,Y,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def C(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,(x,y,z))
def local(b):return b.translate((0,0,-25.147186)).rotate((0,0,0),(1,0,0),-45)
def world(b):return b.rotate((0,0,0),(1,0,0),45).translate((0,0,25.147186))
def rear(b):return b.rotate((0,0,0),(1,0,0),90).translate((0,214,0))
h=local(hood)
front=h.intersect(B(5.3,.4,-20,208.7,114.7,.5))
h=h.cut(B(5,-12,-22,209,115,1))
# Rebate the panel edges and add matching full-length guide channels.
for a,A in [(4,8.8),(205.2,210)]:
 front=front.cut(B(a,-2,-1.5,A,116,1))
for x in [36,178]:
 for y in [19,101]:
  front=front.fuse(cq.Solid.makeCone(4,7,7,(x,y,-10))).clean()
tracks=[]
for x,X,a,A,u,U in [(2.8,5,2.8,8.5,2.8,24),(209,211.2,205.5,211.2,190,211.2)]:
 tracks.extend([B(x,1,-6,X,115,0),B(a,1,-1.25,A,115,0),B(u,1,-10,U,115,-3.25)])
tracks=world(cq.Compound.makeCompound(tracks)).intersect(B(0,0,23.1,214,100,110))
for x in [3.0,200.4]:
 tracks=tracks.cut(B(x,16.65,22,x+10.6,31.35,36.35))
h=world(h).fuse(*tracks.Solids()).clean()
fs=[];rs=[]
def screw(x,y):
 head=C(x,y,0,2.9,1.6).fuse(C(x,y,-8,1.5,8))
 socket=cq.Workplane('XY',origin=(x,y,.75)).polygon(6,2.9).extrude(1).val()
 return head.cut(socket)
for x in [19,195]:
 for t in [31,91]:
  front=front.cut(C(x,t,-4,1.75,5))
  h=h.cut(world(C(x,t,-9.5,2.05,7)))
  fs.append(world(screw(x,t)))
front=world(front).clean()
# Reinforcement stops short of the side rails and both existing grooves.
rib=B(14,209,13,200,101+110,101)
for x,X,z,Z in [(14,68,58,100),(68,95,62,96),(15,47,13,44),(47,69,16,40),(69,195,18,41)]:
 rib=rib.cut(B(x,208,z,X,212,Z))
back=back.fuse(rib).clean()
for x in [8.2,205.8]:
 h=h.fuse(B(2.8 if x<100 else 200.8,201,23.2,13.2 if x<100 else 211.2,210.75,106.9)).clean()
 for z in [44,93]:
  back=back.cut(rear(C(x,z,-1,1.75,5)))
  h=h.cut(rear(C(x,z,3,2.05,7)))
  rs.append(rear(screw(x,z).rotate((x,0,0),(x+1,0,0),0).mirror('XY')))
parts=[base,h,back,front]
for i,b in enumerate(parts):print(i,b.isValid(),len(b.Solids()),round(b.Volume()),flush=True)
for a,b in combinations(range(4),2):print('overlap',a,b,parts[a].intersect(parts[b]).Volume(),flush=True)
hardware=[x for x in cq.importers.importStep(str(src/'Peeling.step')).val().Solids() if x.BoundingBox().xlen<213]
for item in hardware:
 for i,b in enumerate(parts[1:],1):
  vol=b.intersect(item).Volume()
  if vol>.001:print('hardware clash',i,item.Center(),vol,flush=True)
for d in [5,45,90,118]:
 print('slide',d,h.intersect(front.translate((0,-d/2**.5,-d/2**.5))).Volume(),flush=True)
def mesh(b):
 v,f=b.tessellate(.02,.14)
 v=np.array([p.toTuple() for p in v])
 assert len(v)<65536
 return [base64.b64encode(a.tobytes()).decode() for a in [np.rint(v*100).astype('<i2'),np.array(f,dtype='<u2')]]
(out/'preview.json').write_text(json.dumps([mesh(o) for o in parts+[cq.Compound.makeCompound(fs),cq.Compound.makeCompound(rs)]]))

