"""Rev 16. Coordinates in the panel plane, +Y up, outside skin at Z=0."""
from pathlib import Path
import cadquery as cq, numpy as np, trimesh, json,base64,shutil,os
root=Path(__file__).resolve().parent
out=root/'Rev16'
out.mkdir(exist_ok=True)
os.chdir(root)
# Glass center estimated from the photo registered to the four face screws.
gx,gy=107.5,58.0
top=2.5
px,py=gx-2.1,gy+2.5-top
lip=0.8
setback=1.2
throat=17.2
socket_centers=[(x,y) for x in (51,167) for y in (72.975,42.025)]
# Front view. Socket pairs remain fixed. Offsets estimated from the housing edges in the fit photos.
keys=[(x-(.70 if x==51 else .35),y-.25) for x,y in socket_centers]
def loc(b):return b.translate((0,0,-25.147186)).rotate((0,0,0),(1,0,0),-45)
def world(b):return b.rotate((0,0,0),(1,0,0),45).translate((0,0,25.147186))
def box(x,y,w,h,z=-3,Z=0):return cq.Solid.makeBox(w,h,Z-z,(x-w/2,y-h/2,z))
def outline(x,y,w,h,z,r):
 v=cq.Workplane('XY',origin=(x,y,z)).rect(w,h).val()
 return v.fillet2D(r,v.Vertices())
def loft(x,y,sections):
 return cq.Solid.makeLoft([outline(x,y,w,h,z,r) for z,w,h,r in sections],ruled=True)
def save(b,name,dx=5.3,dy=114.7):
 assert b.isValid() and len(b.Solids())==1
 s=b.rotate((0,0,0),(1,0,0),180).translate((-dx,dy,0))
 p=out/(name+'.stl')
 s.exportStl(str(p),.01,.09,relative=False)
 m=trimesh.load_mesh(p,validate=True)
 m.vertices[abs(m.vertices)<1e-5]=0
 m.process(validate=True)
 m.export(p)
 m=trimesh.load_mesh(p)
 print(name,m.is_volume,m.body_count,m.extents,m.volume,flush=True)
 assert m.is_volume and m.body_count==1 and abs(m.volume-s.Volume())<.001*s.Volume()
def mesh(b):
 v,f=b.tessellate(.02,.14)
 assert len(v)<65536
 return [base64.b64encode(a.tobytes()).decode() for a in [np.rint(np.array([p.toTuple() for p in v])*100).astype('<i2'),np.array(f,dtype='<u2')]]
# Plug the previous cutouts before cutting the stepped apertures.
fills=[box(107,57.5,64.4,46.4)]+[box(x,y,21.4,21.4) for x,y in socket_centers]
cuts=[box(gx,gy,71,52,-4,-lip),box(px,py,60,45,-4,1)]
for x,y in keys:
 cuts.append(loft(x,y,[(-3.1,19.6,19.6,1.0),(-1.8,throat,throat,.55),(-.6,throat,throat,.55),(.1,18.6,18.6,.7)]))
def modify(name):
 b=loc(cq.Shape.importBrep(name+'.brep'))
 # Replace the old 6 mm deep insert pockets with the same pockets 1.2 mm deeper.
 posts=[(x,y) for x in (36,178) for y in (19,101)]
 extensions=[cq.Solid.makeCylinder(4,7+setback,(x,y,-17-setback)) for x,y in posts]
 bores=[cq.Solid.makeCylinder(2.05,6.1,(x,y,-17-setback-.1)) for x,y in posts]
 return b.fuse(*fills,*extensions).clean().cut(*cuts,*bores).clean()
blank=modify('Front')
# A lightweight gauge with actual standoffs, all four switches and display aperture.
frame=box(107,57.5,158,103,-19,1)
trim=[box(107,18,115,22,-19,2),box(107,99,115,22,-19,2)]
gauge=blank.intersect(frame).cut(*trim).clean()
# Outside four local switch zones, the complete test piece must match the printed Rev14 geometry.
old=cq.Shape.importBrep('Rev14/LabeledFront.brep')
save(gauge,'Fit-check',28,109)
save(blank,'Front-blank')
for x,y in keys:
 assert blank.intersect(box(x,y,16,16,-5,5)).Volume()<.0001
 assert blank.intersect(box(x,y,19,19,2-setback,6)).Volume()<.0001
assert blank.intersect(box(gx,gy,69,50,-6,-setback)).Volume()<.0001
assert blank.intersect(box(px,py,60,45,-4,1)).Volume()<.0001
for x,y in [(36,19),(36,101),(178,19),(178,101)]:
 assert blank.intersect(cq.Solid.makeCylinder(2.04,6,(x,y,-18.2))).Volume()<.0001
pcb=box(107,60,150,90,-19.8,-18.2)
for part in ['Rev13/Base','Rev11/Hood']:
 assert world(pcb).intersect(cq.Shape.importBrep(part+'.brep')).Volume()<.001
art=modify('Rev12/LabeledFront')
save(art,'03-Front-panel')
zones=[box(x,y,22,22,-3.2,.2) for x,y in socket_centers]
prior=loc(old).cut(*zones)
updated=art.cut(*zones)
assert abs(prior.Volume()-updated.Volume())<.001
assert abs(prior.Area()-updated.Area())<.01
print('Outside switch zones: matching volume and surface area',flush=True)
assert abs((blank.Volume()-art.Volume())-sum(cq.Shape.importBrep('Rev12/'+n+'.brep').Volume() for n in ['Ivory','Amber','Cyan']))<.01
world(art).exportBrep(str(out/'LabeledFront.brep'))
world(art).exportStep(str(out/'03-Front-panel.step'))
for n in ['Front-White.stl','Front-Orange.stl']:shutil.copyfile(root/'Rev12'/n,out/n)
hood=cq.Shape.importBrep('Rev11/Hood.brep')
assert world(blank).intersect(hood).Volume()<.001
# Hardware envelopes in preview only.
keymodels=[box(x,y,15.6,15.6,-7.2,.2).fuse(box(x,y,19,19,4.8,10),box(x,y,5,5,0,5)) for x,y in keys]
(out/'preview.json').write_text(json.dumps([mesh(world(obj)) for obj in [blank,*keymodels,box(px,py,60,45,-9.6,-setback)]]))
print('Validated',flush=True)
