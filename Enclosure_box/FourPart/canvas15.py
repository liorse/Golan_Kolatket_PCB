"""Upgrade the Rev14 canvas in place, retaining drawings and assembly instructions."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
path=root.parent/'Peeling.html'
s=path.read_text(encoding='utf8')
a,b=s.split('const raw=')
r,c=b.split(',canvas=$')
rows=json.loads(r)
base,*legs=json.loads((root/'Rev15/assembly-mesh.json').read_text())
rows[0]=base
rows[23:]=legs
s=a+'const raw='+json.dumps(rows,separators=(',',':'))+',canvas=$'+c
if 'Rev 15 · detachable legs' not in s:
    def edit(old,new):
        global s
        assert old in s,old
        s=s.replace(old,new,1)
    edit('Rev 14 · fitted front panel','Rev 15 · detachable legs')
    edit('Rev 14 front · Rev 13 base','Rev 14 front · Rev 15 base')
    edit('FourPart/Rev14/Peeling-Rev14.sc','FourPart/Rev15/Peeling-Rev15.sc')
    i=s.index('Lower chassis ·')
    j=s.index('</p>',i)
    s=s[:i]+'''Chassis with M3 holes · <a href="FourPart/Rev15/00-Chassis-X1E-Black.3mf" download>X1E project</a> · <a href="FourPart/Rev15/00-Chassis.stl" download>STL</a></p><p>Four bolt-on legs · <a href="FourPart/Rev15/04-Legs-4x-X1E-Black.3mf" download>X1E project</a> · <a href="FourPart/Rev15/04-Legs-4x.stl" download>STL</a> · <a href="FourPart/Rev15/README.md">Mounting instructions</a></p><p><a href="FourPart/Rev15/Peeling-Rev15.step" download>Rev 15 assembly STEP</a>''' +s[j:]
    edit('Rotate the four-piece enclosure','Rotate the enclosure')
    edit('Four printed parts','Enclosure and detachable legs')
    edit('Select Roof to see the curved shoulders and twin vent banks. Drag to orbit. The side vents continue as shallow grooves across the top. The Rev 11 hood fits the Rev 10 plates and chassis.', 'Select Underside to inspect the four 5 mm legs. Each M3 clearance hole sits 23 mm from both edges. Install screw-on rubber feet against the narrow ends. Drag to orbit.')
    edit("const notes=['Rear groove", "const notes=['Four Ø3.4 mm holes for M3 screws on a 168 mm square. Rear groove")
    edit("sel.add(new Option('All components'", """notes.push(...Array(4).fill('5 mm tall with a 3.4 mm through-hole. Place the 16 mm face against the chassis and the rubber foot against the 14 mm face.'));
sel.add(new Option('All components'""")
    edit('[0,1,19,20,21,22,...','[0,1,19,20,21,22,23,24,25,26,...')
    edit("'a2b0bd','a2b0bd'];","'a2b0bd','a2b0bd',...Array(4).fill('323238')];")
    edit('mode===4?![0,1,19,20,21,22]', 'mode===4?![0,1,19,20,21,22,23,24,25,26]')
    edit('i>=12?[0,74,50]', 'i>=23?[0,0,-40]:i>=12?[0,74,50]')
    edit(",'Four parts','Front','Slide','Roof']",",'Exploded','Front','Slide','Roof','Underside']")
    edit('.86,.62][i]','.86,.62,.32][i]')
    edit('.35,.64][i]','.35,.64,-1.23][i]')
    edit('zoom=i===7?', 'zoom=i===8?1.04:i===7?')
    edit('Use the Rev 13 base','Fit the four legs to the Rev 15 base with M3 screws before installing electronics. Use the Rev 15 base') if 'Use the Rev 13 base' in s else None
from hardware15 import install
path.write_text(install(s),encoding='utf8')
