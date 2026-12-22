"""Rev 19 rear fit prototype. Coordinates are assembly X and Z in mm."""
from pathlib import Path
import os, json, zipfile
import cadquery as cq
import trimesh
root=Path(__file__).resolve().parent
folder=dest=root/'Rev19'
dest.mkdir(exist_ok=True)
os.chdir(dest)
def B(x,y,z,X,Y,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def hole(x,z,r):return cq.Solid.makeCylinder(r,9,(x,207,z),(0,1,0))
# Reuse the validated Rev 18 blank without changing any openings.
import shutil
for fn in ['Rear-blank.step','rear-mesh.json']:
 shutil.copyfile(root/'Rev18'/fn,dest/fn)
back=cq.importers.importStep('Rear-blank.step').val()
assert back.isValid()
src=(root/'make_prints.py').read_text(encoding='utf8')
exec(src[src.index('def write_stl'):src.index('for b,n in zip')])
labels=src[src.index('def word'):].replace("'IEC',40,54","'IEC',66,54").replace("'24 V DC',81,95","'24 V DC',26.5,95").replace("'USB',31,48","'USB',26.5,48").replace("word('Lab Automation Unit, Development Branch, PCF (2026)',4.0,201,72,True)","word('Lab Automation Unit,',6,201,71.5,True),word('Development Branch, PCF (2026)',6,201,63.5,True)")
for old,new in [('TC',56.5),('Motor',92.82),('Limits',140.46),('Heater',183.02)]:
 import re
 labels=re.sub("'"+old+"',[0-9]+,48","'"+old+"',"+str(new)+",43",labels)
exec(labels)
src=(root/'color_print.py').read_text(encoding='utf8')
exec(src.split("package('02-Back")[0].replace("Path('Print')","Path('.')").replace('Rev 10','Rev 19'))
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
data[k]=re.sub(b'key="source_offset_([xyz])" value="[^"]+"',rb'key="source_offset_\1" value="0"',meta).replace(b'02-Back-plate"',b'02-Back-plate-Rev19"')
with zipfile.ZipFile('02-Back-plate.3mf','w',8) as z:
 for n,d in data.items():z.writestr(n,d)
print(counts)
