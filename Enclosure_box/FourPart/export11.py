from pathlib import Path
import shutil,trimesh
out=Path('Rev11')
out.mkdir(exist_ok=True)
for p in Path('Print').iterdir():
 if p.name.startswith(('00-','02-','03-','Rear-','Front-','Back-')): shutil.copy2(p,out/p.name)
exec(Path('roof_preview.py').read_text().split('v,f=h.tessellate')[0])
h.exportBrep('Rev11/Hood.brep')
p=out/'01-Hood.stl'
h.rotate((0,0,0),(1,0,0),180).translate((0,214,110)).exportStl(str(p),.01,.09,relative=False)
m=trimesh.load_mesh(p,validate=True)
m.export(p)
m=trimesh.load_mesh(p)
print('hood',m.bounds,m.body_count,m.is_volume,m.volume,flush=True)
assert m.is_volume and m.body_count==1 and abs(m.volume-h.Volume())<40
h.exportStep('Rev11/01-Hood.step')
exec(Path('assembly.py').read_text().replace("Path('Print')","Path('Rev11')").replace("('Hood','01 Hood','lightsteelblue')","('Rev11/Hood','01 Hood','paleturquoise')").replace('Rev 10','Rev 11').replace('Rev10','Rev11').replace("'Peeling-assembly.step'","'Rev11/Peeling-assembly.step'").replace("print(n,b.Center(),flush=True)","assert h.intersect(b).Volume()<0.001,n"))
print('assembled')
