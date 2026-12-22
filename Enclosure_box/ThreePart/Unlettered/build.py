"""Build from the original Peeling.step using CadQuery 2 and trimesh."""
from pathlib import Path
from itertools import combinations
import cadquery as cq
import trimesh

out = Path(__file__).resolve().parent
solids = cq.importers.importStep(str(out.parent/'Peeling.step')).val().Solids()
original, roof = sorted([s for s in solids if s.BoundingBox().xlen > 213], key=lambda s:s.Center().z)
hardware = [s for s in solids if s.BoundingBox().xlen < 213]
def block(x,y,z,X,Y,Z):
    return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))

# Retain the original connector geometry, including the apertures across the old joint.
clearance = 0.25
tongue = 1.6
inner = 211-clearance
outer = 211+tongue+clearance
plate = original.intersect(block(3.3,211,8,210.7,214,107))
for low,high in [(7,12.3),(102.7,108)]:
    plate = plate.cut(block(2,211+tongue,low,212,215,high))
plate = plate.clean()
base = original.cut(block(3,210,8,211,215,111))
base = base.fuse(block(3,209,4,211,214,8),
                 block(3,209,8,211,inner,12),
                 block(3,outer,8,211,214,12)).clean()
hood = roof.fuse(block(3,209,103,211,inner,107),
                 block(3,outer,103,211,214,107)).clean()
parts = [base,hood,plate]
names = ['00-Chassis','01-Hood','02-Back-plate']
assembly = cq.Assembly(name='Peeling')
for part,name,color in zip(parts,names,['steelblue','lightsteelblue','orange']):
    print(name,part.isValid(),len(part.Solids()),part.Volume(),flush=True)
    assert part.isValid() and len(part.Solids())==1
    assembly.add(part,name=name,color=cq.Color(color))
for a,b in combinations(parts,2):
    assert a.intersect(b).Volume()<1e-5
# Full vertical travel of both tongues and shoulders, using solid swept envelopes.
assert base.intersect(block(3.3,211,8,210.7,211+tongue,220)).Volume()<1e-5
assert base.intersect(block(3.3,211,12.3,210.7,214,220)).Volume()<1e-5
assert hood.intersect(block(3.3,211,0,210.7,211+tongue,106.7)).Volume()<1e-5
assert hood.intersect(block(3.3,211,0,210.7,214,102.7)).Volume()<1e-5
for item in hardware:
    if item.BoundingBox().ymax>=209:
        print('Hardware overlap', [round(item.intersect(p).Volume(),5) for p in parts])
assembly.export(str(out/'Peeling-3-part.step'))
for name,part,angle in zip(names,parts,[0,180,90]):
    orient=part.rotate((0,0,0),(1,0,0),angle)
    bb=orient.BoundingBox()
    path=out/(name+'.stl')
    orient.translate((-bb.xmin,-bb.ymin,-bb.zmin)).exportStl(str(path),0.01,0.08,relative=False)
    mesh=trimesh.load_mesh(path,validate=True)
    mesh.export(path)
    mesh=trimesh.load_mesh(path)
    print(name,mesh.extents,mesh.is_volume,mesh.body_count)
    assert mesh.is_volume and mesh.body_count==1
