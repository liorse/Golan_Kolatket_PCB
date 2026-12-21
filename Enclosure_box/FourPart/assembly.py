from pathlib import Path
import cadquery as cq
out=Path('Print')
asm=cq.Assembly(name='Peeling Rev 10')
for name,label,col in [('Base','00 Chassis','steelblue'),('Hood','01 Hood','lightsteelblue'),('LabeledRear','02 Back plate','lightsteelblue'),('LabeledFront','03 Front panel','midnightblue')]:
 b=cq.Shape.importBrep(name+'.brep')
 asm.add(b,name=label,color=cq.Color(col))
asm.export(str(out/'Peeling-Rev10.step'))
print('4 parts exported',flush=True)
for name,col in [('RearInk','midnightblue'),('Ivory','ivory'),('Amber','orange'),('Cyan','turquoise')]:
 asm.add(cq.Shape.importBrep(name+'.brep'),name=name,color=cq.Color(col))
hw=[x for x in cq.importers.importStep('../Peeling.step').val().Solids() if x.BoundingBox().xlen<213]
for b,n in zip(hw,['DC switch','PG7 gland','USB adapter','Motor','Limits','Heater','IEC module','UI PCB','MSP2807 outline','Main PCB','Aluminium bridge','LRS envelope','Key A','Key B','Key X','Key Y','Display glass']):
 print(n,b.Center(),flush=True)
 asm.add(b,name=n,color=cq.Color('seagreen' if 'PCB' in n else 'slategray'))
asm.export('Peeling-assembly.step')

