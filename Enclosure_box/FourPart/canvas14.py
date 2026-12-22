from pathlib import Path
import json,base64,struct,os
root=Path(__file__).resolve().parent
os.chdir(root)
out=root/'Rev14'
ns={'__file__':str(root/'canvas13.py')}
exec(Path('canvas13.py').read_text(encoding='utf-8-sig').rsplit("(root.parent/'Peeling.html').write_text",1)[0],ns)
s=ns['s']
a,b=s.split('const raw=')
r,c=b.split(',canvas=$')
rows=json.loads(r)
for i,data in zip([20,7,8,9,10,11],json.loads((out/'preview.json').read_text())):
 rows[i][1:]=data
for i in [2,3]:
 raw=base64.b64decode(rows[i][1])
 # 1.2 mm inward normal to the 45 degree panel.
 rows[i][1]=base64.b64encode(b''.join(struct.pack('<hhh',x,y+85,z-85) for x,y,z in struct.iter_unpack('<hhh',raw))).decode()
rows[11][0]='Visible display · 60 × 45'
s=a+'const raw='+json.dumps(rows,separators=(',',':'))+',canvas=$'+c
def edit(x,y):
 global s
 assert x in s,x
 s=s.replace(x,y)
edit('Rev 13 · self-supporting chassis rails','Rev 14 · fitted front panel')
edit('Rev 13 base · Rev 12 panels · Rev 11 hood','Rev 14 front · Rev 13 base · Rev 11 hood')
edit('FourPart/Rev13/Peeling-Rev13.sc','FourPart/Rev14/Peeling-Rev14.sc')
edit('FourPart/Rev12/03-Front-panel','FourPart/Rev14/03-Front-panel')
edit('Front STL</a>', 'Front STL</a> · <a href="FourPart/Rev14/Fit-check.stl" download>Fit check STL</a>')
edit("R(76,45.5,64,46,'#fff','',2)+T(108,68,'TFT · 64 × 46')", "R(73,42,71,52,'#414145','',0)+R(76.4,45.5,60,45,'#fff','',0)+T(106.4,68,'TFT · 60 × 45')")
edit("R(x-10.5,y-10.5,21,21,'white','',1.5)", "R(x-9,y-9,18,18,'#555','',.7)+R(x-8.4,y-8.4,16.8,16.8,'white','',.55)")
edit('Rounded openings','Display and switch fit')
edit('21 × 21 keys with R1.5 corners at PCB x 19/135, y 32/63. Antonio Bold titles the four-color front.', 'The four MX openings narrow to 16.8 mm behind the bevel. The switch centers are at PCB X 19/135 and Y 32.025/62.975. The pressed cap should clear the face by about 0.8 mm.')
i=s.index('TFT opening 64')
j=s.index('</aside>',i)
s=s[:i]+'''A 71 × 52 rear pocket clears the 69 × 50 glass. The 60 × 45 window sits 2.1 mm left of the glass center. Frame widths are 2.4 left, 6.6 right and 2.5 top and bottom.</p><aside>Print the fit check first. The estimated glass center is 107.5 from the left and 62 from the top of the full sloping face. The PCB posts reach 18.2 behind the face. Check all pixel edges, the 0.4 mm gap under the lip, and full travel on all four switches before printing the panel.''' +s[j:]
import subprocess,sys
subprocess.run([sys.executable,str(root/'drawing14.py')],check=True)
drawing=base64.b64encode((out/'Fit-check.svg').read_bytes()).decode()
edit("'3D assembly','Front & section'", "'3D assembly','Fit check','Front & section'")
insert=s.index('<section hidden>')
s=s[:insert]+'''<section hidden id="fit-check"><div class="row" style="margin-bottom:12px"><small>Rev 14 / Fit-check prototype</small><button id="fitZoom">Zoom in</button><a href="FourPart/Rev14/Fit-check.svg" download>Download SVG</a><a href="FourPart/Rev14/Fit-check.stl" download>Prototype STL</a><button onclick="window.print()">Print A4</button></div><div id="fitSheet" style="overflow:auto"><img alt="Dimensioned front view of the 158 × 103 mm fit check, switch and display positions, and mounting post section" src="data:image/svg+xml;base64,'''+drawing+'''"></div><p>Print on A4 landscape at 100% with no margins or headers. Check the 50 mm line before using the drawing as a template.</p></section>'''+s[insert:]
edit('</style><main>', '''@media print{@page{size:A4 landscape;margin:0}body:has(#fit-check:not([hidden])) main{padding:0;margin:0;max-width:none}body:has(#fit-check:not([hidden])) main>*:not(#fit-check),#fit-check>*:not(#fitSheet){display:none!important}#fitSheet{overflow:visible!important}#fitSheet img{width:297mm!important;height:210mm!important}}</style><main>''')
edit("$('nav button').className='on';", """$('nav button').className='on';
const fitTab=all('nav button')[1];
function openFit(){if(location.hash==='#fit-check'){fitTab.click();window.scrollTo(0,0)}}
window.addEventListener('hashchange',openFit);openFit();
$('#fitZoom').onclick=function(){const pic=$('#fitSheet img');let zoom=this.textContent==='Zoom in';pic.style.width=zoom?'max(165%,1200px)':'100%';this.textContent=zoom?'Fit sheet':'Zoom in'};
""")
edit('Fit check STL</a>', 'Fit check STL</a> · <a href="#fit-check" onclick="fitTab.click()">Measurement drawing</a>')

edit('>SolidCraft</a>','>SolidCraft</a> · <a href="FourPart/Rev14/Instrument.pdf" target="_blank">Technical drawing · 2 sheets</a> · <a href="FourPart/Rev14/Instrument.sc" download>Editable drawing</a>')
from manual14 import install
s=install(s)
(root.parent/'Peeling.html').write_text(s,encoding='utf8')
