"""Export Rev15 assembly and matching canvas meshes in assembly coordinates."""
from pathlib import Path
import cadquery as cq, numpy as np, base64, json
root=Path(__file__).resolve().parent
out=root/'Rev15'
assembly=cq.Assembly(name='Peeling Rev 15')
rows=[]
def mesh(name,shape):
    v,f=shape.tessellate(.012,.12)
    assert len(v)<65536
    arrays=[np.rint(np.array([p.toTuple() for p in v])*100).astype('<i2'),np.array(f,dtype='<u2')]
    rows.append([name,*[base64.b64encode(a.tobytes()).decode() for a in arrays]])
for file,label,color in [
 ('Rev15/Base','00 Chassis','171719'),('Rev11/Hood','01 Hood','ffffff'),
 ('Rev12/LabeledRear','02 Back plate','171719'),('Rev14/LabeledFront','03 Front panel','171719'),
 ('Rev12/RearInk','Rear lettering','ffffff'),('Rev12/Ivory','Front lettering','ffffff'),
 ('Rev12/Amber','Orange bands','e56b20'),('Rev12/Cyan','White trim','ffffff')]:
    shape=cq.Shape.importBrep(str(root/(file+'.brep')))
    assembly.add(shape,name=label,color=cq.Color(*(c/255 for c in bytes.fromhex(color)),1,True))
    if file=='Rev15/Base': mesh('Chassis',shape)
leg=cq.importers.importStep(str(out/'04-Leg.step')).val().rotate((0,0,0),(1,0,0),180)
for x,side in [(23,'left'),(191,'right')]:
    for y,end in [(23,'front'),(191,'rear')]:
        name=f'Leg - {end} {side}'
        part=leg.translate((x,y,0))
        assembly.add(part,name=name,color=cq.Color(.16,.16,.18,1,True))
        mesh(name,part)
(out/'assembly-mesh.json').write_text(json.dumps(rows,separators=(',',':')))
assembly.export(str(out/'Peeling-Rev15.step'))
