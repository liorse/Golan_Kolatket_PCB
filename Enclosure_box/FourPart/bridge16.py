"""Print an unpowered fit gauge for the aluminum supply bridge, at 1:1."""
from pathlib import Path
import cadquery as cq, ezdxf, numpy as np, trimesh, zipfile, json, re
root=Path(__file__).resolve().parent
out=root/'Rev16'
model=ezdxf.readfile(root.parent/'PSU-bridge.dxf').modelspace()
points=np.array([tuple(p) for line in model.query('LINE') for p in (line.dxf.start,line.dxf.end)])
assert np.allclose(points.min(0),0) and np.allclose(points.max(0),[175,40,0])
holes=[(e.dxf.center.x,e.dxf.center.y,e.dxf.radius) for e in model.query('CIRCLE')]
assert sorted(holes)==sorted([(x,y,1.75) for x in (10,168) for y in (8.5,31.5)]+[(84.5,20,1.75),(139.5,20,1.75)])
part=cq.Solid.makeBox(175,40,3).cut(*(cq.Solid.makeCylinder(r,5,(x,y,-1)) for x,y,r in holes))
assert part.isValid() and len(part.Solids())==1
name='PSU-bridge-fit-only'
path=out/(name+'.stl')
part.exportStl(str(path),.006,.075,relative=False)
m=trimesh.load_mesh(path,validate=True)
assert m.is_volume and m.body_count==1 and m.euler_number==-10
assert np.allclose(m.extents,[175,40,3]) and abs(m.volume-part.Volume())<.1
m.export(path)
with zipfile.ZipFile(root/'Rev13/00-Chassis-X1E-Black.3mf') as z:d={k:z.read(k) for k in z.namelist()}
k='Metadata/project_settings.config'
with zipfile.ZipFile(out/'Fit-check-Rev16-H2D-Pro-PLA.3mf') as z:s=json.loads(z.read(k))
assert s['printer_model']=='Bambu Lab H2D Pro' and 'PLA Basic' in s['filament_settings_id'][0]
settings=dict(enable_support='0',brim_type='no_brim',wall_loops='4',top_shell_layers='15',sparse_infill_density='40%',sparse_infill_pattern='grid',layer_height='0.2',initial_layer_print_height='0.2',enable_prime_tower='1')
s.update(settings)
v=s['different_settings_to_system']
v[0]=';'.join(sorted(set(v[0].split(';'))|set(settings)))
d[k]=json.dumps(s).encode()
k='3D/Objects/object_1.model'
verts=''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%tuple(p) for p in m.vertices)
faces=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)
d[k]=re.sub(b'<mesh>.*?</mesh>',('<mesh><vertices>'+verts+'</vertices><triangles>'+faces+'</triangles></mesh>').encode(),d[k],flags=re.S)
k='3D/3dmodel.model'
d[k]=d[k].replace(b'1 21 21 0"',b'1 87.5 140 0"')
k='Metadata/model_settings.config'
d[k]=re.sub(b'face_count="[0-9]+"',('face_count="%d"'%len(m.faces)).encode(),d[k]).replace(b'00-Chassis-Rev13',b'PSU bridge - unpowered fit only').replace(b'Black chassis',b'175 x 40 x 3 mm').replace(b'key="extruder" value="4"',b'key="extruder" value="1"')
with zipfile.ZipFile(out/(name+'-H2D-Pro.3mf'),'w',8) as z:
 for k,val in d.items():z.writestr(k,val)
print(m.extents,holes,m.volume)
