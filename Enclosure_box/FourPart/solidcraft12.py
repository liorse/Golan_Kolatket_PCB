"""Export Rev 12 artwork in the original assembly coordinates for SolidCraft."""
from pathlib import Path
import cadquery as cq
root=Path(__file__).resolve().parent
out=root/'Rev12'
assembly=cq.Assembly(name='Peeling Rev 12')
for file,label,color in [
 ('Base','00 Chassis','344450'),('Rev11/Hood','01 Hood','ffffff'),
 ('Rev12/LabeledRear','02 Back plate','171719'),('Rev12/LabeledFront','03 Front panel','171719'),
 ('Rev12/RearInk','Rear lettering','ffffff'),('Rev12/Ivory','Front lettering','ffffff'),
 ('Rev12/Amber','Orange bands','e56b20'),('Rev12/Cyan','White trim','ffffff')]:
 shape=cq.Shape.importBrep(str(root/(file+'.brep')))
 paint=cq.Color(*(c/255 for c in bytes.fromhex(color)),1,True)
 assembly.add(shape,name=label,color=paint)
 print(label,len(shape.Solids()),shape.Volume(),flush=True)
 if label=='01 Hood':
  hood=cq.Assembly(name='White hood')
  hood.add(shape,name=label,color=paint)
  hood.export(str(out/'01-Hood.step'))
assembly.export(str(out/'Peeling-Rev12.step'))
