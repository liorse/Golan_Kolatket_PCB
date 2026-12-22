"""Update the current enclosure canvas with the Rev16 face and test piece."""
from pathlib import Path
import json,base64,re
root=Path(__file__).resolve().parent
out=root/'Rev16'
path=root.parent/'Peeling.html'
s=path.read_text(encoding='utf8')
a,r=s.split('const raw=')
r,b=r.split(',canvas=$')
rows=json.loads(r)
for i,mesh in zip((20,7,8,9,10,11),json.loads((out/'preview.json').read_text())):
 rows[i][1:]=mesh
s=a+'const raw='+json.dumps(rows,separators=(',',':'))+',canvas=$'+b
s=re.sub(r'data:image/svg\+xml;base64,[A-Za-z0-9+/=]+','data:image/svg+xml;base64,'+base64.b64encode((out/'Fit-check.svg').read_bytes()).decode(),s)
for old,new in [
 ('Full-size DXF · mm</a>. Cut','Full-size DXF · mm</a> · <a href="FourPart/Rev16/PSU-bridge-fabrication.pdf" target="_blank">Fabrication sheet · A4</a>. Cut'),
 ('Rev 15 · detachable legs','Rev 16 · switch alignment'),
 ('Rev 14 front','Rev 16 front'),('Rev 14 / Fit-check prototype','Rev 16 / Fit-check prototype'),
 ('Rev14/03-Front-panel','Rev16/03-Front-panel'),('Rev14/Fit-check','Rev16/Fit-check'),
 ('>SolidCraft</a>','>SolidCraft · Rev 15</a>'),('>Technical drawing · 2 sheets','>Rev 14 drawing · 2 sheets'),
 ('>Editable drawing</a>','>Rev 14 editable drawing</a>'),('>Rev 15 assembly STEP','>Rev 15 assembly STEP'),
 ('>Prototype STL</a><button','>Prototype STL</a><a download href="FourPart/Rev16/Fit-check-Rev16-H2D-Pro-PLA.3mf">H2D Pro · gray PLA</a><button'),
 ('The four MX openings narrow to 16.8 mm behind the bevel.', 'The Rev 16 openings narrow from 18.4 to 17.2 mm. Relative to the PCB socket centers, the left pair moves 0.70 mm left and the right pair 0.35 mm left. Both rows move 0.25 mm down. Check these photo estimates on the prototype.'),
 ("[52,53,'A ","[51.3,53.275,'A "),("[52,84,'B ","[51.3,84.225,'B "),("[168,53,'X ","[167.65,53.275,'X "),("[168,84,'Y ","[167.65,84.225,'Y "),
 ("R(x-9,y-9,18,18,'#555','',.7)+R(x-8.4,y-8.4,16.8,16.8,'white'","R(x-9.2,y-9.2,18.4,18.4,'#555','',.7)+R(x-8.6,y-8.6,17.2,17.2,'white'"),
 ('pair([51,167],[47.025,77.975])','pair(i===3?[47.35,163.7]:[50.3,166.65],[47.275,78.225])'),
 ('rect(x-8.4,y-8.4,16.8,16.8,ink,1)','rect(x-8.6,y-8.6,17.2,17.2,ink,1)')]:
 s=s.replace(old,new)
assert 'Rev 16 front' in s and 'Fit-check-Rev16-H2D-Pro-PLA.3mf' in s
path.write_text(s,encoding='utf8')
