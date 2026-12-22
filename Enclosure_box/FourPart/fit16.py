from pathlib import Path
import re,json,struct,zipfile
root=Path(__file__).resolve().parent
out=root/'Rev16'
# Studio recenters meshes on save. Use the original identity transform for the raw STL.
with zipfile.ZipFile(root/'Rev13/00-Chassis-X1E-Black.3mf') as z:d={k:z.read(k) for k in z.namelist()}
cfg='Metadata/project_settings.config'
with zipfile.ZipFile(root/'Rev14/Fit-check-H2D-Pro-PLA.3mf') as z:d[cfg]=z.read(cfg)
model='3D/3dmodel.model'
d[model]=d[model].replace(b'1 21 21 0"',b'1 96 108.5 0"')
assert b'1 96 108.5 0"' in d[model]
verts={};faces=[]
for t in struct.iter_unpack('<12fH',(out/'Fit-check.stl').read_bytes()[84:]):
 faces.append(tuple(verts.setdefault(t[i:i+3],len(verts)) for i in (3,6,9)))
v=''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%p for p in verts)
tri=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%p for p in faces)
k='3D/Objects/object_1.model'
d[k]=re.sub(b'<mesh>.*?</mesh>',('<mesh><vertices>'+v+'</vertices><triangles>'+tri+'</triangles></mesh>').encode(),d[k],flags=re.S)
k='Metadata/model_settings.config'
d[k]=re.sub(b'face_count="[0-9]+"',('face_count="%d"'%len(faces)).encode(),d[k]).replace(b'00-Chassis-Rev13',b'Front Fit Check Rev16').replace(b'Black chassis',b'Fit-check').replace(b'key="extruder" value="4"',b'key="extruder" value="3"')
assert 'PLA Basic' in json.loads(d['Metadata/project_settings.config'])['filament_settings_id'][2]
with zipfile.ZipFile(out/'Fit-check-Rev16-H2D-Pro-PLA.3mf','w',8) as z:
 for k,val in d.items():z.writestr(k,val)
