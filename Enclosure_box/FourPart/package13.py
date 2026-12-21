import os,zipfile,re,json,sys
from pathlib import Path
import trimesh
out=Path('Rev13')
model=trimesh.load_mesh(out/'00-Chassis.stl')
with zipfile.ZipFile('Rev12/00-Chassis-X1E-Black.3mf') as src:
 d={n:src.read(n) for n in src.namelist()}
k='3D/Objects/object_1.model'
v=''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%tuple(x) for x in model.vertices)
f=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(x) for x in model.faces)
d[k]=re.sub(b'<mesh>.*?</mesh>',f'<mesh><vertices>{v}</vertices><triangles>{f}</triangles></mesh>'.encode(),d[k],flags=re.S)
for machine,filament,x,y in [('H2D-Pro',1,68,53),('X1E',4,21,21)]:
 data=d.copy()
 if filament==1:
  with zipfile.ZipFile(out/'00-Chassis-H2D-Pro-Black.3mf') as saved:
   data['Metadata/project_settings.config']=saved.read('Metadata/project_settings.config')
 k='3D/3dmodel.model'
 data[k]=data[k].replace(b'1 21 21 0"',f'1 {x} {y} 0"'.encode())
 k='Metadata/model_settings.config'
 data[k]=re.sub(b'face_count="[0-9]+"',f'face_count="{len(model.faces)}"'.encode(),data[k]).replace(b'key="extruder" value="4"',f'key="extruder" value="{filament}"'.encode()).replace(b'Black PLA Matte',b'Black chassis').replace(b'00-Chassis"',b'00-Chassis-Rev13"')
 with zipfile.ZipFile(out/f'00-Chassis-{machine}-Black.3mf','w',8) as z:
  for n,b in data.items():z.writestr(n,b)
