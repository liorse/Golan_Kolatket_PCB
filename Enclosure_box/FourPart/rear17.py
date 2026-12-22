"""Rev 17 rear fit prototype. Coordinates are assembly X and Z in mm."""
from pathlib import Path
import os, json, zipfile
import cadquery as cq
import trimesh
root=Path(__file__).resolve().parent
folder=dest=root/'Rev17'
dest.mkdir(exist_ok=True)
os.chdir(dest)
def B(x,y,z,X,Y,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def hole(x,z,r):return cq.Solid.makeCylinder(r,9,(x,207,z),(0,1,0))
back=cq.Shape.importBrep('../Rear.brep')
# Restore the skin at the three old openings. Keep the tongue and rails intact.
back=back.fuse(B(15,211,60,94,214,98),B(16,211,14,46,214,43)).clean()
back=back.cut(B(14,208,58,94,211,100),B(14,208,13,47,211,44)).clean()
back=back.cut(B(41.8,207,61.8,90.2,216,96.2),hole(26.5,79,6.1),hole(26.5,28,11.1)).clean()
assert back.isValid() and len(back.Solids())==1
for part in ['Hood','Base']:
 assert back.intersect(cq.Shape.importBrep('../'+part+'.brep')).Volume()<.001
for x,z,r in [(26.5,28,11.09),(26.5,79,6.09)]:
 assert back.intersect(hole(x,z,r)).Volume()<.001
assert back.intersect(B(41.81,207,61.81,90.19,216,96.19)).Volume()<.001
back.exportStep('Rear-blank.step')
src=(root/'make_prints.py').read_text(encoding='utf8')
exec(src[src.index('def write_stl'):src.index('for b,n in zip')])
labels=src[src.index('def word'):].replace("'IEC',40,54","'IEC',66,54").replace("'24 V DC',81,95","'24 V DC',26.5,95").replace("'USB',31,48","'USB',26.5,48").replace("word('Lab Automation Unit, Development Branch, PCF (2026)',4.0,201,72,True)","word('Lab Automation Unit,',6,201,71.5,True),word('Development Branch, PCF (2026)',6,201,63.5,True)")
exec(labels)
src=(root/'color_print.py').read_text(encoding='utf8')
exec(src.split("package('02-Back")[0].replace("Path('Print')","Path('.')").replace('Rev 10','Rev 17'))
package('02-Back-plate',[('02-Back-plate','Black','171719'),('Rear-Inlay','White','FFFFFF')])
with zipfile.ZipFile('02-Back-plate.3mf','a',8) as z, zipfile.ZipFile('../Rev12/02-Back-plate.3mf') as old:
 z.writestr('Metadata/project_settings.config',old.read('Metadata/project_settings.config'))
 assert z.testzip() is None
# Use native split objects so Bambu Studio recognizes the plate in offline slicing.
import re
with zipfile.ZipFile('../Rev11/02-Back-plate-X1E-Arachne.3mf') as old:
 data={n:old.read(n) for n in old.namelist() if not n.endswith('.png') and n!='Metadata/plate_1.json'}
with zipfile.ZipFile('02-Back-plate.3mf') as z:
 meshes=re.findall(b'<mesh>.*?</mesh>',z.read('3D/3dmodel.model'),re.S)
 data['Metadata/project_settings.config']=z.read('Metadata/project_settings.config')
assert len(meshes)==2
counts=[m.count(b'<triangle ') for m in meshes]
it=iter(meshes)
k='3D/Objects/object_1.model'
data[k]=re.sub(b'<mesh>.*?</mesh>',lambda m:next(it),data[k],flags=re.S)
k='3D/3dmodel.model'
data[k]=re.sub(b'(<component [^>]*transform=")[^"]+',rb'\g<1>1 0 0 0 1 0 0 0 1 0 0 0',data[k])
k='Metadata/model_settings.config'
vals=iter([sum(counts)]+counts)
meta=re.sub(b'face_count="[0-9]+"',lambda m:b'face_count="%d"'%next(vals),data[k])
meta=re.sub(b'key="matrix" value="[^"]+"',b'key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"',meta)
data[k]=re.sub(b'key="source_offset_([xyz])" value="[^"]+"',rb'key="source_offset_\1" value="0"',meta).replace(b'02-Back-plate"',b'02-Back-plate-Rev17"')
with zipfile.ZipFile('02-Back-plate.3mf','w',8) as z:
 for n,d in data.items():z.writestr(n,d)
print(counts)
