"""Rev15 chassis and detachable legs. Run with CadQuery 2.8, trimesh and scipy."""
from pathlib import Path
import math, re, zipfile, json
import cadquery as cq
import trimesh
import numpy as np

root = Path(__file__).resolve().parent
out = root / "Rev15"
out.mkdir(exist_ok=True)
base = cq.Shape.importBrep(str(root / "Rev13/Base.brep"))
centers = [(x,y) for x in (23,191) for y in (23,191)]
radius = 1.7
def cylinder(x,y,z,r,h):
    return cq.Solid.makeCylinder(r,h,(x,y,z))

# Check flat seating and internal wrench clearance before drilling.
for x,y in centers:
    assert abs(base.intersect(cylinder(x,y,-1,8,5)).Volume()-math.pi*8**2*4)<.001
    assert base.intersect(cylinder(x,y,4.01,6,8)).Volume()<.001
body = base.cut(*(cylinder(x,y,-1,radius,6) for x,y in centers)).clean()
assert abs(base.Volume()-body.Volume()-16*math.pi*radius**2)<.001
assert body.isValid() and len(body.Solids()) == 1
body.exportStep(str(out/'00-Chassis.step'))
body.exportBrep(str(out/'Base.brep'))
leg = cq.Solid.makeCone(8,7,5).cut(cylinder(0,0,-1,radius,7))
assert leg.isValid()
leg.exportStep(str(out/'04-Leg.step'))
assy = cq.Assembly(name='Chassis with detachable legs')
assy.add(body,name='Base')
for i,(x,y) in enumerate(centers):
    assy.add(leg.rotate((0,0,0),(1,0,0),180).translate((x,y,0)),name=f'Leg {i+1}')
assy.export(str(out/'Chassis-with-legs.step'))
group = cq.Compound.makeCompound([leg.translate((x,y,0)) for x in (8,28) for y in (8,28)])

def package(shape,name,count,offset):
    path = out/(name+'.stl')
    shape.exportStl(str(path),.01,.09 if count==1 else .035,relative=False)
    m = trimesh.load_mesh(path,validate=True)
    m.export(path)
    m = trimesh.load_mesh(path)
    assert m.is_volume and m.body_count==count and np.allclose(m.bounds[0],0)
    assert abs(m.volume/shape.Volume()-1)<.001
    print(name,m.bounds,m.body_count,m.volume,flush=True)
    with zipfile.ZipFile(root/'Rev13/00-Chassis-X1E-Black.3mf') as z:
        data={k:z.read(k) for k in z.namelist()}
    settings = json.loads(data['Metadata/project_settings.config'])
    assert settings['printer_model']=='Bambu Lab X1E'
    if name == '00-Chassis':
        # Tree supports miss one region on the chassis. Keep the leg profile separate.
        overrides = dict(enable_support='1', support_type='normal(auto)',
                         support_style='grid', support_remove_small_overhang='0')
        settings.update(overrides)
        # Studio rebuilds the process from its preset and this override list on open.
        changed = settings['different_settings_to_system']
        changed[0] = ';'.join(sorted(set(changed[0].split(';')) | set(overrides)))
        data['Metadata/project_settings.config'] = json.dumps(settings, indent=4).encode()
    vertices=''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%tuple(v) for v in m.vertices)
    triangles=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)
    k='3D/Objects/object_1.model'
    mesh=f'<mesh><vertices>{vertices}</vertices><triangles>{triangles}</triangles></mesh>'
    data[k],num=re.subn(b'<mesh>.*?</mesh>',mesh.encode(),data[k],flags=re.S)
    assert num==1
    k='3D/3dmodel.model'
    data[k]=data[k].replace(b'1 21 21 0"',f'1 {offset} {offset} 0"'.encode())
    k='Metadata/model_settings.config'
    data[k]=re.sub(b'face_count="[0-9]+"',f'face_count="{len(m.faces)}"'.encode(),data[k])
    data[k]=data[k].replace(b'00-Chassis-Rev13',(name+'-Rev15').encode()).replace(b'Black chassis',name.encode())
    with zipfile.ZipFile(out/(name+'-X1E-Black.3mf'),'w',8) as z:
        for key,value in data.items():
            z.writestr(key,value)
package(body,'00-Chassis',1,21)
package(group,'04-Legs-4x',4,110)
