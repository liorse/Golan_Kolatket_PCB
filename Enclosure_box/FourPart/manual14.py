from pathlib import Path
from html import escape
import tempfile
out=Path(__file__).resolve().parent/'Rev14'
ink='#193348'; teal='#00796f'; orange='#ce5117'; pale='#d6eee9'; grey='#e1e8ed'; white='#ffffff'
def R(x,y,w,h,c=white,r=5):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{ink}" stroke-width="1.6"/>'
def T(x,y,t,n=15,c=ink):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{n}" font-weight="650" fill="{c}">{escape(t)}</text>'
def L(x,y,u,v,c=ink,arrow=False):
 return f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{3 if arrow else 1.6}" marker-end="url(#go)" />' if arrow else f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="1.6"/>'
def A(x,y,u,v):return L(x,y,u,v,orange,True)
def C(x,y,r=5,c=white):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{ink}" stroke-width="2"/>'
def box(x,y,w,h,t,c=white,n=15):return R(x,y,w,h,c)+T(x+w/2,y+h/2+5,t,n)
def holes(x,y,w,h):return ''.join(C(a,b) for a in [x,x+w] for b in [y,y+h])
def panel(x,y):
 return R(x,y,300,154,ink)+R(x+94,y+46,112,83,pale)+T(x+150,y+29,'2D EXFOLIATOR',17,white)+''.join(R(x+a,y+b,29,29,orange) for a in [38,233] for b in [46,101])+holes(x+13,y+32,274,98)
steps=[]
def step(phase,title,caption,pic,items,gate):
 steps.append((phase,title,caption,pic,items,gate))
step('Preparation','Identify the hardware','Board identification • match the printed connector labels',
box(105,16,330,50,'Which controller is fitted?',grey)+L(270,66,270,95)+L(132,95,408,95)+L(132,95,132,126)+L(408,95,408,126)+
R(10,126,245,194,pale)+R(285,126,245,194,'#ffe5d5')+
''.join(T(x,161+39*i,t,16) for x,lines in [(132,['DISCRETE • 24 V','J1   VIN_24V','J2   A1 A2 B1 B2','J8   Micro-B or USB-C']),(408,['LEGACY • 6–7 V','J1   POWER_IN_6-7V','J2   DM542T link','External driver'])] for i,t in enumerate(lines))+
T(132,363,'USE THIS GUIDE',17,teal)+T(408,363,'STOP • NO 24 V',17,orange),
[('Confirm the board revision','Start with populated, tested boards. Match J1 and J2 to the discrete KiCad design. The older Main_Board fabrication list belongs to the 6–7 V controller.'),
('Lay out the four prints','Use the Rev 13 base, Rev 11 white hood, Rev 12 rear and Rev 14 front. Gather the UI board, LCD, four MX switches and caps, rear fittings, bridge and LRS-75-24 supply.'),
('Isolate all energy','Unplug mains, USB and external feeds. Secure against reconnection and have stored energy and absence of voltage checked. Keep the stage stationary and heater cold. The DC toggle leaves mains connected.')],
'Proceed only with a verified 24 V discrete board. Mains work and electrical safety tests require qualified personnel.')
step('Preparation','Dry-fit the four prints','Assembly order • exploded side view, operator at left',
'<path d="M85 147 L185 47 H468 V148 H445 V70 H195 L102 164 Z" fill="white" stroke="#193348" stroke-width="2"/>'+T(330,32,'01   WHITE HOOD')+
'<path d="M43 240 L146 137 L161 152 L58 255Z" fill="#193348"/>'+T(55,93,'03   FRONT',14)+A(42,207,102,147)+
R(445,179,22,111,ink)+T(397,210,'02   REAR')+A(456,296,456,325)+
R(60,331,417,33,ink)+T(270,353,'00   CHASSIS',16,white)+A(263,104,263,294)+
T(278,390,'214 × 214 footprint   /   110 nominal height'),
[('Prepare the parts','Remove supports and burrs from the vents, tongue edges, screw seats and tracks. Check the base for rocking. Use a hand driver, calipers, an insert tool and a continuity meter.'),
('Test the slides','Feed the front up both tracks from the lower end of the detached hood. Seat the rear in the base and lower the hood vertically. Check every hole before separating the parts again.'),
('Install 24 M3 × 4 inserts','With electronics removed, test a spare bore first. Fit four inserts per group for the main PCB, UI PCB, bridge towers, side tabs, front and rear fasteners. Keep each square and flush. Let it cool before threading.')],
'The panels slide by hand and the holes align without screw pressure. Check screw depth in each boss before final assembly.')
step('Lower assembly','Mount the controller','Top view • rear at top, upper hardware omitted',
R(83,8,374,374,grey)+R(94,19,352,352,white)+T(270,43,'REAR CONNECTORS')+
R(177,115,198,166,pale)+holes(187,125,178,146)+T(276,174,'MAIN PCB',19)+T(276,199,'113.5 × 95')+
T(135,192,'USB',14)+T(410,192,'TC',14)+A(174,187,156,187)+A(378,187,391,187)+
T(270,353,'FRONT • UI LINKS')+A(253,273,253,326)+A(283,273,283,326)+
''.join(C(x,y,11,grey)+C(x,y,4) for x in [158,433] for y in [117,157]),
[('Locate the short posts','Set the open base on a flat surface with the front toward you. The four shorter posts carry the controller. Leave the tall posts free for the supply bridge.'),
('Check orientation and clearance','Place the main board component-side up with USB left and thermocouple input right. Check the underside for long leads. All four mounting holes must sit over the posts without board flex.'),
('Fasten and label','Start four M3 × 6 pan screws with suitable insulating washers. Tighten evenly by hand. Label both ends of each harness now, including the two separate six-way display links.')],
'The board is flat and clear of the base. The USB plug fits, and no screw head or washer contacts a component or exposed trace.')
step('Lower assembly','Populate the rear plate','Exterior view • lettering upright, lower tongue down',
R(9,68,522,250,ink)+R(22,319,496,8,grey)+holes(24,100,492,160)+T(155,132,'Designed by Dr. Lior Segev',16,white)+
T(344,104,'24 V DC',14,white)+C(344,145,19,grey)+C(344,145,7)+R(400,96,97,80,grey)+R(436,106,51,60,ink)+C(418,119,9)+C(418,151,9)+T(448,196,'IEC',14,white)+
''.join(T(x,237,t,14,white)+(box(x-w/2,250,w,38,p,pale,14) if w else C(x,269,r,grey)) for x,t,w,p,r in [(88,'Heater',80,'2',0),(200,'Limits',100,'4',0),(319,'Motor',100,'4',0),(397,'TC',0,'',16),(463,'USB',0,'',24)])+
A(91,339,91,379)+A(449,339,449,379)+T(270,368,'Seat in the base groove'),
[('Fit the three terminal blocks','From the outside, place Heater, Limits and Motor left to right. Use six M3 screws and nuts sized for the flange stack. Keep the mating plugs removable.'),
('Fit the other four devices','Install the TC cable gland and USB feedthrough, then the DC toggle and fused IEC inlet. Check each latch or nut against the actual plate thickness. Keep fuse access clear.'),
('Seat the panel','With labels facing outward, lower the bottom tongue into the chassis groove. Support the plate while routing wires. Leave the rear screws out until the hood is seated.')],
'Check the row from outside. The order reverses from inside. No fitting rotates, pulls out or obstructs the upper tongue.')

step('Lower assembly','Route the low-voltage harnesses','Main board pin order • read pin 1 on the PCB',
''.join(box(6,11+64*i,127,45,j,pale)+L(133,34+64*i,165,34+64*i)+box(165,11+64*i,369,45,t,white,16) for i,(j,t) in enumerate([('J1   Supply','VIN_24V   /   GND'),('J2   Motor','A1   /   A2   /   B1   /   B2'),('J3   Limits','LIM_X_IN   /   GND   /   LIM_Y_IN   /   GND'),('J6   Heater','+24 V   /   HEATER_SW'),('J7   Sensor','TC_P_IN   /   TC_N_IN'),('J8   USB','Panel feedthrough → matching USB lead')])),
[('Trace each conductor','With power disconnected, check pin numbers against the actual schematic. Keep each motor winding together. Route X to home and Y to the far limit with their respective returns. Label the removable plugs.'),
('Separate signal and load cables','Route the thermocouple through the PG7 gland with correct polarity, away from motor, heater and mains wiring. HEATER_SW is a switched return. Never bond it to the chassis.'),
('Plan access before the bridge','Fit the USB lead for the actual J8 variant. Leave slack for both front links. Secure wiring away from screw tips, vents and bridge edges. Leave J1 and external loads disconnected for testing.')],
'Continuity matches the schematic end to end. Confirm load ratings and protection separately. The diagram gives net order, not the physical view of a plug.')
step('Power module','Fit the supply bridge','Bar plan • dimensions in mm, origin at front left',
T(270,25,'175 × 40 × 3  ALUMINUM   /   6 × Ø3.5')+R(25,66,490,112,grey,1)+holes(53,89.8,442.4,64.4)+
''.join(C(25+2.8*x,122,5,orange)+T(25+2.8*x,106,str(x),13) for x in [84.5,139.5])+T(72,201,'0,0   FRONT')+L(25,178,25,202)+
T(270,233,'Tower X   10 / 168      •      Y   8.5 / 31.5')+T(270,257,'Supply X   84.5 / 139.5      •      Y   20')+
box(204,278,277,53,'LRS-75-24',pale)+R(25,332,490,10,grey,0)+A(261,384,261,349)+A(416,384,416,349)+A(53,281,53,323)+A(495,281,495,323)+T(133,305,'Towers ↓',14)+T(338,375,'PSU ↑',14),
[('Prepare the bar off the assembly','Use PSU-bridge.dxf. Deburr the six holes and all edges, then remove chips. The end with holes 10 mm from the edge goes left as viewed from the front.'),
('Fasten the supply from below','Orient the terminals left. Pass two M3 × 6 pan screws with washers upward through the bar into the supply. Check the actual thread locations and allowed penetration against the manufacturer drawing.'),
('Lower onto four towers','Verify clearance over the tallest components and cables. Start four M3 × 8 button screws from above, then tighten evenly. Keep all terminals accessible to the qualified installer.')],
'The supply sits above the bar. Nothing bears on the controller. Verify the actual screw engagement before tightening.')
step('Electrical review','Check the power system','Functional boundaries • qualified installer review only',
box(53,19,434,63,'Fused IEC inlet   •   mains remains live with DC off','#ffe5d5')+A(270,87,270,119)+
box(53,126,434,62,'LRS-75-24   /   protected terminals',grey)+L(14,217,526,217,teal)+
T(270,243,'24 V DC SIDE',15,teal)+box(53,258,184,57,'DC switch',pale)+A(242,286,294,286)+box(301,258,186,57,'J1   controller',pale)+
T(270,362,'Protective earth and bonding require separate checks',15),
[('Qualified personnel only','Use the approved electrical design and actual inlet and supply documentation. Verify mains rating, fuse selection, protective earth, bonding of accessible metal, wire ratings and strain relief. This drawing is not a mains wiring diagram.'),
('Inspect the barriers','Require guarded terminals, secure insulation and separation from signal wiring. Check enclosure material, heat, ventilation and fire protection for the intended lab use. Stop if the protective design is incomplete.'),
('Release the DC supply','Have a qualified person verify insulation, earth continuity, overcurrent protection and regulated 24 V polarity using a protected test setup with J1 disconnected. Isolate again and verify dead before connecting J1.')],
'Record electrical approval before operating. Unplug the IEC cord to isolate mains. The front STOP control and DC toggle cannot provide mains isolation.')
step('Operator panel','Fit the LCD and switches','Front view and enlarged horizontal section through glass',
panel(120,12)+T(172,77,'A',16,white)+T(172,133,'B',16,white)+T(367,77,'X',16,white)+T(367,133,'Y',16,white)+
T(270,202,'60 × 45 opening   •   center shifted 2.1 left')+
R(16,231,72,25,ink,0)+R(400,231,124,25,ink,0)+R(16,256,42,80,ink,0)+R(481,256,43,80,ink,0)+
R(65,273,409,49,pale,1)+T(270,303,'69 × 50 glass')+A(270,266,270,239)+
T(270,360,'71 × 52 rear pocket   /   2.2 deep')+T(270,385,'0.8 lip   •   nominal glass gap 0.4',14,teal),
[('Test the Rev 14 coupon first','Use the fit-check print with the real board. Confirm the 2.4 mm left and 6.6 mm right glass margins and 2.5 mm top and bottom. Check that the lip clears the glass without pressure.'),
('Seat the UI board from behind','Remove keycaps. Viewed from the front, the MSP2807 header is on the right with pin 1 low. Align all four switch housings and the rear pocket. Seat the board on all four posts with four M3 × 6 pan screws and washers.'),
('Refit the caps and test travel','A is START/STOP, B SET/HOME, X +/CAL and Y minus. Press each cap fully and release. Check the 16.8 mm throats for rubbing and inspect the mask around each switch.')],
'No visible switch PCB, clipped pixels or glass contact. If the board rocks or a key sticks, remove it and correct the fit before proceeding.')
step('Operator panel','Slide in the front and link it','Hood off the chassis • support both halves during connection',
R(93,5,354,169,grey)+R(106,15,328,160,white)+panel(120,60)+A(68,206,68,37)+A(472,206,472,37)+
T(270,240,'MAIN BOARD                           FRONT PCB',14)+
''.join(box(12,y,109,43,j,pale)+A(126,y+21,407,y+21)+box(414,y,113,43,k,grey)+T(266,y+13,t,14) for y,j,k,t in [(254,'J4','J1','LINK_A   •   1 → 1 … 6 → 6'),(326,'J5','J2','LINK_B   •   1 → 1 … 6 → 6')]),
[('Engage both tracks','Keep the hood off the base. Feed both long edges of the front into the lower ends of the tracks. Slide upward to the stops. Start four M3 × 8 panel screws and tighten evenly.'),
('Check LINK_A from pin 1 to 6','Main J4 to front J1 carries +3V3, GND, SPI_SCK, SPI_MOSI, TFT_CS and TFT_DC. Confirm pin numbers at both ends with a continuity meter.'),
('Check LINK_B from pin 1 to 6','Main J5 to front J2 carries TFT_RST, TFT_BL, BTN_A, BTN_B, BTN_X and BTN_Y. Support the hood beside the base while connecting both cables. Leave a service loop.')],
'Both links are straight through and labeled at each end. Confirm no short between +3V3 and GND. Never suspend the hood by the wiring.')
step('Final assembly','Close the enclosure','Rear view • lower the hood before installing screws',
'<path d="M45 145 V60 Q45 25 80 25 H460 Q495 25 495 60 V145 H476 V53 H64 V145Z" fill="white" stroke="#193348" stroke-width="2"/>'+
A(146,76,146,152)+A(394,76,394,152)+T(270,114,'LOWER EVENLY')+
R(50,177,440,149,ink)+R(60,166,420,11,grey)+holes(70,195,400,113)+R(31,328,478,30,ink)+
T(270,213,'REAR PLATE',16,white)+''.join(R(93+75*i,264,60,28,pale) for i in range(3))+C(350,278,14,white)+C(407,278,17,white)+R(367,193,79,45,grey)+
A(2,238,44,238)+A(538,238,496,238)+T(270,388,'4 rear screws   /   2 side screws per side'),
[('Inspect the open assembly','Remove loose hardware and debris. Confirm that wire restraints and guards are fitted. Keep the UI cables clear of the supply, rear tongue, side lips and screw paths. Photograph the harness routing for service.'),
('Lower the hood vertically','Guide the top groove over the rear tongue while engaging the base lips. If the seam stays open, lift the hood and find the obstruction. Never pull a gap closed with screws.'),
('Secure the shell','Start four M3 × 8 rear panel screws and four M3 × 8 side button screws. Tighten in alternating corners. Fit rubber feet on the flat underside without covering openings.')],
'The seams are even, vents clear and rear connectors secure. Recheck key travel and confirm the enclosure sits flat.')
step('Commissioning','Verify one function at a time','Release sequence • stop at the first failed check',
''.join(box(42,y,456,52,t,pale if i==4 else white,16)+(A(270,y+55,270,y+74) if i<4 else '') for i,(y,t) in enumerate(zip(range(3,396,82),['01    Closed enclosure   /   loads isolated','02    Display, controls and idle state','03    Sensor polarity and both limit inputs','04    Guarded motion, then controlled heating','05    Record results and release for use']))),
[('Start without active loads','After electrical approval, power the closed controller with motor and heater disconnected. Confirm idle state, clear display, firmware version and correct key inputs in a safe diagnostic mode. Stop for unexplained resets or output commands.'),
('Check the external equipment','Isolate before changing connections. Verify the temperature reading and direction of response, then each home and far limit independently. Confirm motor current, heater rating, independent overtemperature cutoff and emergency stop before enabling outputs.'),
('Test under supervision','Use the approved stage procedure for a short low-speed move with heat disabled. Verify direction and stopping. Test heating separately at a supervised low setpoint. Stop and isolate for unexpected motion, rising temperature or any fault.')],
'Record the unit ID, board and firmware revisions, tester, date and results. Release only after all safety checks pass. External stage construction requires its own drawings.')

def build():
 pages=''
 for i,(phase,title,caption,pic,items,gate) in enumerate(steps,1):
  refs={1:'<a href="https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333">OSHA 1910.333</a>',6:'<a href="../../PSU-bridge.dxf">Bridge DXF</a>',7:'<a href="https://www.meanwell.com/Upload/PDF/LRS-75/LRS-75-SPEC.PDF">MEAN WELL LRS-75</a> &nbsp; <a href="https://www.bulgin.com/pdf/pdf.php?sku=BZV03%2FZ0000%2F04">Bulgin inlet</a>',8:'<a href="Fit-check.svg">Fit-check drawing</a>'}.get(i,'')
  pages+=f"""<article><header>2D EXFOLIATOR &nbsp; / &nbsp; ASSEMBLY MANUAL <span>{phase.upper()} &nbsp; • &nbsp; {i:02} / {len(steps)}</span></header>
  <h1>{title}</h1><main><figure><svg viewBox="0 0 540 400" role="img" aria-label="{caption}"><defs><marker id="go{i}" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="{orange}"/></marker></defs>{pic.replace('#go)','#go'+str(i)+')')}</svg><figcaption>{caption}</figcaption></figure>
  <div>{''.join(f'<h3><b>{k}</b> {h}</h3><p>{t}</p>' for k,(h,t) in enumerate(items,1))}</div></main>
  <aside><strong>CHECK</strong>{gate}</aside><footer>REV 14 &nbsp; / &nbsp; DIMENSIONS IN mm &nbsp; / &nbsp; SCHEMATIC VIEWS • DO NOT SCALE <span>{refs}</span></footer></article>"""
 return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>2D Exfoliator | Assembly manual</title><base target="_blank"><style>
 *{box-sizing:border-box}body{margin:0;background:#eaf0f3;color:#193348;font:16px/1.4 'Segoe UI',Arial,sans-serif}nav,header,footer,aside{display:flex;align-items:center;gap:12px}nav{position:sticky;top:0;background:#193348;padding:10px;justify-content:center;flex-wrap:wrap}button,select,nav a{font:600 14px 'Segoe UI',sans-serif;background:white;color:#193348;border:none;padding:9px 13px;border-radius:5px;cursor:pointer;max-width:95vw}button:disabled{opacity:.4}nav a{background:#ffb27c;text-decoration:none}
 article{display:none;max-width:1180px;margin:14px auto;background:white;padding:28px 36px}article.show{display:block}header,footer{justify-content:space-between;font-size:13px;font-weight:700;letter-spacing:1px;color:#00796f;border-bottom:2px solid;padding-bottom:10px}footer{font-size:11px;border:0;padding:15px 0 0;color:#536876}a{color:#006961}h1{font-size:34px;line-height:1.16;margin:20px 0}main{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center}figure{margin:0;background:#f2f6f8;padding:14px;border-radius:8px}svg{width:100%;display:block;font-family:Arial}figcaption{font-size:13px;text-align:center;margin:14px 0 0;color:#435f71}h3{font-size:17px;margin:0 0 4px}b{display:inline-block;text-align:center;border-radius:50%;background:#00796f;color:white;width:23px;font-size:14px;line-height:23px}p{margin:0 0 14px}p:last-child{margin:0}aside{margin-top:20px;background:#fff0e4;padding:14px;border-left:4px solid #ce5117}strong{color:#993d11;letter-spacing:1px;font-size:13px}
 @media screen and (max-width:830px){main{display:block}figure{margin-bottom:20px}article{padding:18px}nav{position:static}header,footer{flex-wrap:wrap}h1{font-size:26px}}
 @page{size:A4 landscape;margin:0}@media print{body{background:white;font-size:15.5px;print-color-adjust:exact;-webkit-print-color-adjust:exact}nav{display:none}article,article.show{display:flex;flex-direction:column;width:297mm;height:209mm;padding:11mm 12mm;margin:0;break-after:page}article:last-of-type{break-after:auto}main{flex:1}footer{margin-top:auto}h1{margin:16px 0 8px}aside{margin-top:12px}a[href$=".dxf"],a[href$=".svg"]{display:none}}
 </style><nav><button id="prev">← Back</button><select aria-label="Assembly step"></select><button id="next">Next →</button><a href="Assembly-manual.pdf">PDF · 11 sheets</a><a href="Instrument.pdf">Technical drawings</a></nav>"""+pages+"""
 <script>
 let pages=[...document.querySelectorAll('article')], menu=document.querySelector('select'), back=document.querySelector('#prev'),forward=document.querySelector('#next');
 pages.forEach((p,i)=>menu.add(new Option((i+1)+' / '+p.querySelector('h1').textContent,i)));
 function show(i){menu.selectedIndex=i;pages.forEach((p,k)=>p.classList.toggle('show',i===k));back.disabled=i===0;forward.disabled=i===pages.length-1;window.scrollTo(0,0)}
 menu.onchange=()=>show(menu.selectedIndex);back.onclick=()=>show(menu.selectedIndex-1);forward.onclick=()=>show(menu.selectedIndex+1);show(0)
 </script></html>"""
def install(s):
 doc=build()
 (out/'Assembly-manual.html').write_text(doc,encoding='utf8')
 if 'id="manual"' in s:
  return s
 s=s.replace("'Fit check','Front & section'","'Fit check','Assembly manual','Front & section'").replace('203.4 × 114.3 × 17 · face down','203.4 × 114.3 × 18.2 · face down')
 pos=s.index('<section hidden><div class="grid"><article><small>02A')
 s=s[:pos]+'''<section hidden id="manual"><iframe title="Illustrated assembly manual" style="display:block;width:100%;height:clamp(830px,95vh,1100px);border:0" src="FourPart/Rev14/Assembly-manual.html"></iframe></section>'''+s[pos:]
 s=s.replace("const fitTab=", """function openManual(){if(location.hash==='#manual')all('nav button')[2].click()}
 window.addEventListener('hashchange',openManual);openManual();
 const fitTab=""").replace('>SolidCraft</a>','>SolidCraft</a> · <a href="#manual" onclick="all(\'nav button\')[2].click()">Assembly manual</a>')
 s=s.replace('<small>05 / Connectivity','<p><b>24 V discrete controller only.</b> Never apply 24 V to the legacy 6–7 V Main_Board. Check board identity in the assembly manual first.</p><small>05 / Connectivity')
 return s
if __name__=='__main__':
 from playwright.sync_api import sync_playwright
 import pypdfium2 as pdf
 canvas=out.parent.parent/'Peeling.html'
 canvas.write_text(install(canvas.read_text(encoding='utf8')),encoding='utf8')
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',headless=True)
  p=browser.new_page()
  p.on('pageerror',lambda e:print(str(e)[:90]))
  p.goto((out/'Assembly-manual.html').as_uri())
  p.emulate_media(media='print')
  print(p.evaluate('[...document.querySelectorAll("article")].map(a=>a.clientHeight-a.scrollHeight)'))
  p.pdf(path=str(out/'Assembly-manual.pdf'),print_background=True,prefer_css_page_size=True)
  p.emulate_media(media='screen')
  p.goto(canvas.as_uri()+'#manual')
  f=p.frame_locator('#manual iframe')
  assert f.locator('article.show').is_visible()
  for i in range(10):f.locator('#next').click(timeout=3000)
  print(f.locator('article.show h1').inner_text())
  browser.close()
 d=pdf.PdfDocument(out/'Assembly-manual.pdf')
 assert len(d)==len(steps)
 for i,page in enumerate(d):
  page.render(scale=.45).to_pil().save(Path(tempfile.gettempdir())/f'checkmanual{i}.png')
