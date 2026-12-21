from pathlib import Path
import json,re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
root=Path(__file__).resolve().parent
font=instantiateVariableFont(TTFont(root/'Antonio.ttf'),{'wght':700})
glyphs=font.getGlyphSet()
pen=SVGPathPen(glyphs)
x=0
for ch in '2D EXFOLIATOR':
 g=glyphs[font.getBestCmap()[ord(ch)]]
 g.draw(TransformPen(pen,(1,0,0,1,x,0)))
 x+=g.width+65
title=f'<path fill="#fff1c7" transform="translate(35 22) scale({89/x} {-14/font["OS/2"].sCapHeight})" d="{pen.getCommands()}"/>'
s=(root/'Rev09-source.html').read_text('utf8')
a,b=s.split('const raw=')
rows,c=b.split(',canvas=$')
r=json.loads(rows)
for i,n,m in zip([0,1,19,20,21,22],['Chassis','Hood and rails','Reinforced back plate','Sliding front panel','Front screws','Rear screws'],json.loads((root/'preview.json').read_text())):
 if i<len(r):r[i]=[n,*m]
 else:r.append([n,*m])
s=a+'const raw='+json.dumps(r,separators=(',',':'))+',canvas=$'+c
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def region(a,b,t):
 global s
 i=s.index(a);j=s.index(b,i)
 s=s[:i]+t+s[j:]
sub('Rev 09 · single-color preview','Rev 10 · four-part preview')
sub('three-piece enclosure','four-piece enclosure')
region('The solid roof','</p><select','Slide the front panel up both side guides with the hood off. Four M3 screws lock it to the guides. Four more secure the rear plate to reinforced side supports.')
region('<a href="ThreePart/Peeling-3-part.step"','<p class="sub"><a href="Peeling.sc">','<details><summary>Previous three-part files · Rev 07</summary><a href="ThreePart/Peeling-3-part.step">STEP</a> · <a href="ThreePart/Peeling-3-part.zip">STLs</a></details>')
sub('The single-color front combines a segmented frame with four key legends.','Antonio Bold titles the four-color front. The four Ø10 mm PCB posts taper to Ø14 mm at the panel.'.replace('Ø10','Ø8'))
sub('Slide-in back plate','Screw-retained back plate')
region('All seven ports fit','<h3>Phoenix','A 2 mm inner reinforcement brings the main web to 5 mm. Connector seats remain 3 mm. Four Ø3.5 holes at X8.2/205.8 and Z44/93 accept M3 screws into the hood. Coordinates use the front-left underside as origin. Test retention under cable pull.</p>')
region('Print the chassis floor down','<p>Use ASA','Plan for the base floor down, hood inverted and both panels face down. Use separate, flush color regions for the artwork. Front colors are graphite, ivory, amber and cyan. Use the same material family in all four slots. Thin lettering, adhesion and insert sizes need a test coupon. The existing downloads are from Rev 07.</p>')
sub('Print the back plate without supports. Check the hood bosses and window spans for local supports.','Inspect rail overhangs and the rear edge steps in the slicer.')
sub('All three STLs passed closed-volume checks. The CAD checks found no overlap between printed parts or with the seven rear devices. The panel insertion path is clear.','The four CAD shells have no modeled overlap. The front panel cleared the hood at four sampled slide positions. No Rev 10 print or pull test has been performed.')
sub('Remove four side screws.','Remove four rear screws and four side screws. Support the back plate.')
sub('Keep the PSU wiring stationary.','Keep the PSU wiring stationary. With the hood off, remove the four front screws and slide the panel down the incline.')
sub('207.4 × 98.7 × 3 · flat\']','207.4 × 98.7 × 5 · face down\'],[\'03 Front panel\',\'1\',\'203.4 × 114.3 × 17 · face down\']')
sub("'M3 × 4 inserts','16','8 boards, 4 bridge towers, 4 side tabs'","'M3 × 4 inserts','24','8 boards, 4 bridge towers, 4 side tabs, 8 panels'],['M3 × 8 panel screws','8','4 front and 4 rear · verify engagement'")
sub('Print the lower chassis','Print the lower chassis') if 'Print the lower chassis' in s else None
sub('Print the chassis upright, hood inverted and back plate flat. Clear the grooves and dry-fit all three parts.','Dry-fit all four parts. Check the full slide with the hood off before fitting any electronics.')
sub('Fit 16 heat-set inserts.','Trial-fit 24 heat-set inserts.')
sub('Screw the front PCB to the inside of the hood.','Fit the PCB to the reinforced front posts. Slide the panel up the detached hood from its lower edge and secure the four front screws.')
sub('and fasten from the sides.','and install the four side screws and four rear screws.')
region('<text x="35" y="20.8"','<path d="M130',title+'\n')
region('<text style="fill:#152f3a;letter-spacing:.5px"','</g></g>`;','<path d="M96 112H139 M100 109H118 Q124 109 129 105 L135 101 M106 106H116 Q121 106 125 102 L129 99" fill="none" stroke="#65dfe6" stroke-width="1.6" stroke-linecap="round"/>')
sub('const frontArt=`<g fill="#152f3a"','const frontArt=`<g fill="#f4ab43"')
sub('M8 33V22','M10 33V22')
sub('29 26V33Z','29 26V33Z')
sub('M8 35','M10 35')
sub('H8Z','H10Z')
sub('M8 57','M10 57')
sub('M8 66','M10 66')
sub('M8 88','M10 88')
sub('M8 97','M10 97')
sub('Q8 112 8 97','Q10 112 10 97')
sub('H206','H204')
sub('Q206 26 206 36','Q204 26 204 36')
sub('Q206 112','Q204 112')
sub('<path d="M33 26','<path fill="#65dfe6" d="M33 26')
sub('<path d="M67 34','<path fill="#65dfe6" d="M67 34')
sub('<path d="M85 34','<path fill="#65dfe6" d="M85 34')
sub('<path d="M130 10h33v10h-33zM165','<path fill="#65dfe6" d="M130 10h33v10h-33z"/><path d="M165')
sub('style="fill:#152f3a','style="fill:#fff1c7')
sub('let face=R(1,6,214,120)',"let face=R(1,6,214,120,'#233649')")
sub("S('#face',216,133,face);","for(let x of [20,196])for(let y of [35,95])face+=C(x,y,2.9);S('#face',216,133,face);")
sub("S('#rear',220,116,rear+","for(let x of [11.2,208.8])for(let y of [21,70])rear+=C(x,y,2.9);S('#rear',220,116,rear+")
sub("const rearArt=","const ports=[[174,56,'IEC'],[133,15,'24 V DC'],[183,62,'USB'],[156,62,'TC'],[125,62,'Motor'],[79,62,'Limits'],[36,62,'Heater']].map(([x,y,label])=>`<text x=\"${x}\" y=\"${y}\" text-anchor=\"middle\" dominant-baseline=\"central\" font-family=\"Arial\" font-weight=\"bold\" font-size=\"5.8\" fill=\"#152f3a\">${label}</text>`).join('');const rearArt=")
sub('>${rearArt}</g></svg>', '>${rearArt}${ports}</g></svg>')
sub('bodyId==1.','bodyId==20.')
sub("if((bodyId==19. && abs(p.y-213.4)<.015))v=vec3(.065,.105,.135);","")
sub("'3bb591'];","'3bb591','c5dbdf','263b4f','a2b0bd','a2b0bd'];")
sub('[0,1,19,...','[0,1,19,20,21,22,...')
sub('Lift the complete hood with the front PCB. Disconnect the two front links before moving it away.','Side guides run along the incline. Remove the rear and side screws before lifting the hood.')
sub("207.4 × 98.7 × 3 mm. Print flat, stepped face up. Both 1.6 mm tongues engage the matching grooves.'];","5 mm reinforced web with 3 mm connector lands and four M3 fasteners.','Slide the 1.5 mm edge tongues into both guides. Four flared PCB posts support the board.','Four M3 × 8 screws into the inclined rails.','Four M3 × 8 screws into the reinforced side supports.'];")
region('20 modeled bodies','</p>\':','Four printed parts</h3><p>Choose Four parts to separate the shell, then Slide to inspect the front guides. The peeling icon replaces SYS / 02. The colors show the proposed inlays. Print files remain at Rev 07.')
sub('Three prints','Four parts')
sub('mode===4?![0,1,19].includes(i):mode===1?[1,2,3,7,8,9,10,11]', 'mode===6?![1,20,21].includes(i):mode===4?![0,1,19,20,21,22].includes(i):mode===1?[1,2,3,7,8,9,10,11,20,21,22]')
region('let shift=','vec(\'offset\'',"""let shift=mode===6?(i===20?[0,-84,-84]:i===21?[0,-111,-57]:[0,0,0]):i===1?[0,0,156]:[20,2,3,7,8,9,10,11].includes(i)?[0,-109,76]:i===21?[0,-128,95]:i===22?[0,99,50]:i>=12?[0,74,50]:i===5||i===6?[0,0,62]:[0,0,0];""")
sub('idx<0?[107,107,55+80*e]', 'idx<0&&mode===6?[107,90-40*e,65-40*e]:idx<0?[107,107-18*e,55+80*e]')
sub('320+180*e','320+(mode===6?85:220)*e')
sub('2.67,0][i]','1.02,0,.86][i]')
sub('.34,Math.PI/4][i]','.52,Math.PI/4,.35][i]')
sub('i===4?1.28','i===4?1.05')
sub('spread.value=i===4?82:0','spread.value=i===4?88:i===6?72:0')
sub("'Four parts','Front'","'Four parts','Front','Slide'")
sub('mode!==4&&mode!==0','mode!==4&&mode!==0&&mode!==6')
sub('if(idx===19)','if(idx===20){yaw=0;el=Math.PI/4}if(idx===19)')
sub('The 1.6 mm tongues','The front has 1.5 mm edge tongues in 2 mm channels. Slide it in from below with the hood removed. The rear 1.6 mm tongues')
sub("The peeling icon replaces SYS / 02. The colors show the proposed inlays.","Drag Separate to the left to seat the panel. Adjust the four filament colors below.")
sub('<div id="info"></div>','''<div id="info"></div><div class="row" id="inks" style="margin:12px 0;justify-content:flex-start;gap:14px"></div>''')
sub("art.src='data:image/svg+xml;", """const inks=['#263b4f','#fff1c7','#f4ab43','#65dfe6'],custom=inks.slice();
function repaint(){
const paint=frontArt.replace(/#fff1c7|#f4ab43|#65dfe6/g,c=>custom[inks.indexOf(c)]);
bodies[20].col=custom[0].slice(1).match(/../g).map(t=>parseInt(t,16)/255);
art.src='data:image/svg+xml;""")
sub('>${frontArt}<g transform="translate(0 120)">','>${paint}<g transform="translate(0 120)">')
sub('const un=k=>',"""}
['Panel','Type','Bands','Trim'].forEach((name,i)=>{const l=document.createElement('label'),picker=document.createElement('input');picker.type='color';picker.value=inks[i];picker.style='width:32px;height:23px;padding:0;border:0;vertical-align:middle;cursor:pointer';picker.oninput=()=>{custom[i]=picker.value;repaint()};l.append(picker,' '+name);$('#inks').append(l)});
const un=k=>""")
sub('draw=()=>{if(!canvas.clientWidth)', 'repaint();draw=()=>{if(!canvas.clientWidth)')
sub("i===20?[0,-84,-84]:i===21?[0,-111,-57]:[0,0,0]","i===20?[0,-85*Math.max(0,e-.15)/.85,-85*Math.max(0,e-.15)/.85]:i===21?[0,-30*Math.min(1,e/.15),30*Math.min(1,e/.15)]:[0,0,0]")
sub("shift.map((x,k)=>x*e-center[k])","shift.map((x,k)=>x*(mode===6?1:e)-center[k])")
sub('mode===6?![1,20,21].includes(i)','mode===6?(![1,20,21].includes(i)||i===21&&e>.15)')
sub("i===4?1.05:i===3?1.36","i===4?1.18:i===3?Math.min(2,1.5*canvas.clientWidth/canvas.clientHeight)")
sub('Three printed','Four printed') if 'Three printed' in s else None
sub('Z44/93','Z44/93')
sub("H30V19Q29 21 29 26V33Z","H30V19Q29 21 29 26V33Z")
sub("M183 10h18a5 5 0 010 10h-18z","M183 10h16a5 5 0 010 10h-16z")
sub('M10 33V22Q8 8','M10 33V22Q10 8')
sub("M10 97H29","M10 97H29")
sub("The 214 × 120 sloped face","The 214 × 120 sloped face")
sub("The four Ø8 mm PCB posts taper to Ø14 mm at the panel.","The four Ø8 mm PCB posts flare to Ø14 mm at the panel. The full-length tracks locate both side edges. Install four M3 × 8 screws at X19/195, 29 and 89 mm down the slope.")
sub('M3 × 8 screws at X19/195','M3 × 8 screws at X19/195')
sub('id="railCut"', 'id="railCut"')
sub('style="fill:#fff1c7" x="51" y="64"', 'style="fill:#fff1c7" x="51" y="64"')
sub("Rev 10 · four-part preview","Rev 10 · four-part enclosure")
sub('Print files remain at Rev 07.', 'The 3MF files use numbered filament slots. Assign your colors in the slicer.')
sub("The existing downloads are from Rev 07.","Open the Rev 10 panel 3MF files as multipart objects. Check supports beneath the long edge steps.")
sub("The artwork is a canvas preview only.","The 3MF includes the color inlays. The STL carries recessed artwork.")
sub("<details><summary>Previous",'<p><a href="FourPart/Print/02-Back-plate.3mf" download>Back plate · two-color 3MF</a> · <a href="FourPart/Print/02-Back-plate.stl" download>Engraved STL</a></p><p><a href="FourPart/Peeling-Rev10.zip">Full Rev 10 package</a> · <a href="FourPart/Print/Peeling-Rev10.sc">SolidCraft</a> · <a href="FourPart/Print/README.txt">Print notes</a></p><details><summary>Previous')
(src:=root.parent/'Peeling.html').write_text(s,encoding='utf8')

