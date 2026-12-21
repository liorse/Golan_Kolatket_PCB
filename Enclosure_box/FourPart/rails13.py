"""Add printable support below the chassis rails, keeping all vent apertures."""
from pathlib import Path
import cadquery as cq, numpy as np,trimesh,json,base64
root=Path(__file__).resolve().parent
out=root/'Rev13'
out.mkdir(exist_ok=True)
base=cq.Shape.importBrep(str(root/'Base.brep'))
# Slopes meet the 3 mm wall at Z17.2 and the original rail at Z19.5.
# A narrow continuation under the 0.3 mm lip closes the ends at the bosses.
def ramp(y,Y,w):
 wire=cq.Wire.makePolygon([(3,y,19.5-w),(3+w,y,19.5),(3,y,19.5)],close=True)
 return cq.Solid.extrudeLinear(wire,[],(0,Y-y,0))
spans=[(17,31,.3),(31,43,2.3)]+[(46+6*i,49+6*i,2.3) for i in range(14)]+[(130,180,2.3),(180,194,.3)]
left=[ramp(*s) for s in spans]
webs=left+[w.mirror('YZ',(107,0,0)) for w in left]
b=base.fuse(*webs).clean()
print('volume',b.Volume(),b.Volume()-base.Volume(),sum(w.Volume() for w in webs),flush=True)
assert b.isValid() and len(b.Solids())==1
assert abs(b.Volume()-base.Volume()-sum(w.Volume() for w in webs))<.01
for part in ['Rev11/Hood','Rev12/LabeledFront','Rev12/LabeledRear']:
 obj=cq.Shape.importBrep(str(root/(part+'.brep')))
 assert cq.Compound.makeCompound(webs).intersect(obj).Volume()<1e-5
b.exportBrep(str(out/'Base.brep'))
b.exportStep(str(out/'00-Chassis.step'))
p=out/'00-Chassis.stl'
b.exportStl(str(p),.01,.09,relative=False)
m=trimesh.load_mesh(p,validate=True)
m.export(p)
m=trimesh.load_mesh(p)
assert m.is_volume and m.body_count==1 and np.allclose(m.bounds,[[0,0,0],[214,214,51]])
print(m.bounds,m.volume,len(m.faces),flush=True)
v,f=b.tessellate(.02,.14)
assert len(v)<65536
(out/'base.json').write_text(json.dumps([base64.b64encode(a.tobytes()).decode() for a in [np.rint(np.array([p.toTuple() for p in v])*100).astype('<i2'),np.array(f,dtype='<u2')]]))
