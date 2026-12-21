from pathlib import Path
import cadquery as cq,numpy as np,base64,json
from math import sqrt
root=Path(__file__).resolve().parent
h=cq.Shape.importBrep(str(root/'Hood.brep'))
def box(x,y,z,X,Y,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def mirror(a):return a.mirror('YZ',(107,0,0))
# Close Rev 10's right-hand vents before placing the paired banks.
h=h.fuse(box(211,107,72,214,196,99)).clean()
def corner(y,r,inside=False):
 x=3 if inside else 0
 z=110-x
 pt=lambda u,v:cq.Vector(u,y,v)
 a=pt(x,z-r); b=pt(x+r,z); mid=pt(x+r-r/sqrt(2),z-r+r/sqrt(2))
 pts=[b,pt(x+r,z+1),pt(x-1,z+1),pt(x-1,z-r),a]
 if inside:pts=[b,pt(x,z),a]
 return cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(a,mid,b)]+[cq.Edge.makeLine(l,k) for l,k in zip(pts,pts[1:])])
def loft(inside):
 return cq.Solid.makeLoft([corner(y,r,inside) for y,r in ([(87,.2),(101,6),(191,6),(200,.2)] if inside else [(87,2.61),(101,9),(191,9),(200,2.61)])],ruled=True)
inside=loft(True)
h=h.fuse(inside,mirror(inside)).clean()
outside=loft(False)
h=h.cut(outside,mirror(outside)).clean()
print('Round',h.isValid(),len(h.Solids()),flush=True)
# Continuous channel around the rolled corner. Upper portion is a blind recess.
cutters=[]
for y in np.linspace(105,187,14):
 r=1.4
 side=box(-1,y-r,82,5,y+r,101.1).fuse(cq.Solid.makeCylinder(r,6,(-1,y,82),(1,0,0)))
 curve=box(-1,y-r,101,9,y+r,111).cut(cq.Solid.makeCylinder(7.8,5,(9,y-2.5,101),(0,1,0)))
 top=box(9,y-r,108.8,18,y+r,111).fuse(cq.Solid.makeCylinder(r,2.2,(18,y,108.8)))
 cut=side.fuse(curve,top).clean()
 cutters.extend([cut,mirror(cut)])
h=h.cut(*cutters).clean()
print(h.Volume(),h.isValid(),len(h.Solids()),flush=True)
assert h.isValid() and len(h.Solids())==1
for name in ['Base','Front','Rear']:
 assert h.intersect(cq.Shape.importBrep(str(root/(name+'.brep')))).Volume()<1e-6
v,f=h.tessellate(.02,.14)
print(len(v),len(f),flush=True)
assert len(v)<65536
data=[base64.b64encode(a.tobytes()).decode() for a in (np.rint(np.array([p.toTuple() for p in v])*100).astype('<i2'),np.array(f,dtype='<u2'))]
(root/'Roof11.json').write_text(json.dumps(data))

