import cv2,numpy as np,cadquery as cq,shapely as sh,trimesh
from pathlib import Path
im=cv2.imread('artwork.png',-1)
def world(b):return b.rotate((0,0,0),(1,0,0),45).translate((0,0,25.147186))
def local(b):return b.translate((0,0,-25.147186)).rotate((0,0,0),(1,0,0),-45)
def wire(r):return cq.Wire.makePolygon([(x,120-y,-.6) for x,y in list(r.coords)[:-1]],close=True)
panel=local(cq.Shape.importBrep('Front.brep'))
cs=[]
for name,color in [('Ivory','fff1c7'),('Amber','f4ab43'),('Cyan','65dfe6')]:
 b,g,r=bytes.fromhex(color)[::-1]
 mask=cv2.inRange(im,(b-4,g-4,r-4,125),(b+4,g+4,r+4,255))
 contours,hier=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
 def ring(c):return (cv2.approxPolyDP(c,1.55,True).reshape(-1,2)+.5)/40
 polys=[]
 for i,c in enumerate(contours):
  if hier[0,i,3]!=-1 or cv2.contourArea(c)<75:continue
  outer=ring(c)
  holes=[ring(cc) for k,cc in enumerate(contours) if hier[0,k,3]==i and cv2.contourArea(cc)>50]
  p=sh.Polygon(outer,holes).buffer(0)
  polys.append(p)
 p=sh.union_all(polys).intersection(sh.box(9.15,5.7,204.85,119))
 for x in [19,195]:
  for y in [29,89]:p=p.difference(sh.Point(x,y).buffer(3.35,quad_segs=14))
 pieces=[v.simplify(.035) for v in sh.get_parts(p) if v.area>.1]
 print(name,len(pieces),p.area,flush=True)
 def extrude(d):return cq.Compound.makeCompound([cq.Solid.extrudeLinear(wire(v.exterior),[wire(h) for h in v.interiors],(0,0,d)) for v in pieces])
 obj=extrude(.6)
 assert obj.isValid()
 world(obj).exportBrep(name+'.brep')
 cs.append(extrude(.85))
vol=panel.Volume()
panel=panel.cut(*cs)
print(panel.isValid(),len(panel.Solids()),vol-panel.Volume(),sum(x.Volume() for x in cs)*.6/.85,flush=True)
assert panel.isValid() and len(panel.Solids())==1
world(panel).exportBrep('LabeledFront.brep')
for name,file in [('LabeledFront','03-Front-panel'),('Ivory','Front-Ivory'),('Amber','Front-Amber'),('Cyan','Front-Cyan')]:
 obj=local(cq.Shape.importBrep(name+'.brep')).rotate((0,0,0),(1,0,0),180).translate((-5.3,114.7,0))
 path='Print/'+file+'.stl'
 obj.exportStl(path,.01,.09,relative=False)
 m=trimesh.load_mesh(path,validate=True)
 m.vertices[abs(m.vertices)<1e-5]=0
 m.process(validate=True)
 m.export(path)
 m=trimesh.load_mesh(path)
 print(file,m.bounds,m.is_volume,m.body_count,flush=True)
 assert m.is_volume

