from pathlib import Path
import cadquery as cq
import trimesh
import numpy as np
folder=Path(__file__).resolve().parent
exec((folder/'geometry.py').read_text().split('parts=[base')[0])
dest=folder/'Print'
dest.mkdir(exist_ok=True)
def write_stl(shape,name):
 p=dest/(name+'.stl')
 shape.exportStl(str(p),.01,.09,relative=False)
 m=trimesh.load_mesh(p,validate=True)
 m.apply_translation(-m.bounds[0])
 m.export(p)
 m=trimesh.load_mesh(p)
 print(name,m.extents,m.is_volume,m.body_count,m.volume,flush=True)
 assert m.is_volume and abs(m.volume-shape.Volume())<.001*shape.Volume()
 return m
def flip(b):return b.rotate((0,0,0),(1,0,0),180)
def bedback(b):return b.translate((0,-214,0)).rotate((0,0,0),(1,0,0),-90)
def bedfront(b):return flip(local(b))
def save(b,n):
 assert b.isValid() and len(b.Solids())==1
 b.exportBrep(str(folder/(n+'.brep')))
for b,n in zip([back,base,h,front],['Rear','Base','Hood','Front']):save(b,n)
print('flat face',bedfront(front).BoundingBox().zmin,bedback(back).BoundingBox().zmin,flush=True)
write_stl(bedback(back),'Back-blank')
write_stl(base,'00-Chassis')
write_stl(flip(h),'01-Hood')
write_stl(bedfront(front),'Front-blank')
def word(label,size,x,z,left=False):
 t=cq.Workplane().text(label,size,.8,fontPath='C:/Windows/Fonts/arialbd.ttf',combine=False).val()
 b=t.BoundingBox()
 if left:
  t=t.translate((-b.xmin,0,-.6))
  print(label,b.xlen,b.ymin,b.ymax,flush=True)
 else:t=t.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-.6))
 return t.rotate((0,0,0),(1,0,0),90).rotate((0,0,0),(0,0,1),180).translate((x,214,z))
tools=[word(label,5.8,x,z) for label,x,z in [('IEC',40,54),('24 V DC',81,95),('USB',31,48),('TC',58,48),('Motor',89,48),('Limits',135,48),('Heater',178,48)]]
tools.extend([word('Designed by Dr. Lior Segev',6.8,201,83.5,True),word('Lab Automation Unit, Development Branch, PCF (2026)',4.0,201,72,True),B(101,213.4,76.7,201,214.2,77.3)])
engraved=back.cut(*tools)
print('cut',back.Volume()-engraved.Volume(),sum(t.Volume() for t in tools)*.75,flush=True)
assert abs(back.Volume()-engraved.Volume()-sum(t.Volume() for t in tools)*.75)<.1
save(engraved,'LabeledRear')
write_stl(bedback(engraved),'02-Back-plate')
ink=cq.Compound.makeCompound([s for t in tools for s in t.intersect(back).Solids()])
ink.exportBrep(str(folder/'RearInk.brep'))
inkmesh=write_stl(bedback(ink),'Rear-Inlay')


ib=bedback(ink).BoundingBox()
inkmesh.apply_translation((ib.xmin-3.3,ib.ymin-8,0))
inkmesh.export(dest/'Rear-Inlay.stl')
engraved.exportStep(str(dest/'02-Back-plate.step'))
