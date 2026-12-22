/* 2D Exfoliator enclosure, Rev 18. Box coordinates in mm: X right, Y to the rear, Z up,
   origin at the front-left corner of the chassis underside. Hole positions come from the STEP files. */
{
const $ = id => document.getElementById(id);
const R2 = Math.SQRT1_2;
// Point on the sloped panel: x, s = distance up the slope, d = depth behind the outer face.
const SP = (x, s, d) => [x, (s + d) * R2, 25.147 + (s - d) * R2];
const IN = [0, R2, -R2], OUT = [0, -R2, R2];       // into the slope from outside / toward the operator

/* ================= fastening steps =================
   own: part that carries the hardware. pts: seat points in tightening order. dir: direction of travel.
   pose: 'down' turns the work so the tool points down. cam: azimuth, elevation, distance.
   sec: layers of the cross-section, thickness in mm from the head (or from the bore mouth). */
const STEPS = [
 {id:'i1', kind:'insert', name:'Board posts', own:'chassis', show:['chassis'], c:[111,105,10], cam:[-25,42,400],
  pts:[[58,62,14],[163.5,149,14],[163.5,62,14],[58,149,14]], dir:[0,0,-1], sec:{bore:6, boss:8, part:'Chassis short post'},
  title:'Inserts 1–4: short posts for the main board', way:'From above, straight down',
  text:['Set the bare chassis on the bench, front toward you.','Use the four short round posts. Their tops are 14 mm above the underside.','Press each insert until it is flush with the post.'],
  stop:'A tilted insert will tilt the screw. Straighten it while the plastic is still soft.'},
 {id:'i2', kind:'insert', name:'Bridge towers', own:'chassis', show:['chassis'], c:[122,145,30], cam:[-25,38,400],
  pts:[[43,139,51],[201,162,51],[201,139,51],[43,162,51]], dir:[0,0,-1], sec:{bore:7, boss:12, part:'Chassis tall tower'},
  title:'Inserts 5–8: tall towers for the supply bridge', way:'From above, straight down',
  text:['Keep the chassis flat and support it under the towers.','Press one insert into each hole in the tower tops, 51 mm above the underside.'],
  stop:'All four tower tops must stay level. A raised insert will rock the aluminum bar.'},
 {id:'i3', kind:'insert', name:'Chassis sides', own:'chassis', show:['chassis'], c:[107,107,25], cam:[-32,30,560], cam2:[32,30,560], pose:'down',
  pts:[[210.7,24,29.5],[210.7,187,29.5],[3.3,24,29.5],[3.3,187,29.5]], dirs:[[-1,0,0],[-1,0,0],[1,0,0],[1,0,0]], sec:{bore:6.6, boss:12, part:'Chassis side tab'},
  title:'Inserts 9–12: side tabs', way:'From outside, one side at a time',
  text:['Stand the chassis on its side so the holes face up.','Press in the two inserts on this side, let them cool, then turn it over for the other two.'],
  stop:'The hood wall passes only 0.3 mm from these faces. An insert that sticks out will scrape or jam the hood.'},
 {id:'i4', kind:'insert', name:'Hood tracks', own:'hood', show:['hood'], c:[107,48,68], cam:[-28,40,400], pose:'down',
  pts:[SP(19,91,3.25),SP(195,31,3.25),SP(195,91,3.25),SP(19,31,3.25)], dir:IN, sec:{bore:6.25, boss:12, part:'Hood side track'},
  title:'Inserts 13–16: tracks for the front panel', way:'From the open front, square to the slope',
  text:['Prop the hood so its sloped opening faces up.','The holes are in the two side tracks where the front panel will slide.','Press each insert flush.'],
  stop:'The front panel slides past with only 0.25 mm of clearance. Run a straightedge along both tracks. Nothing may stick out.'},
 {id:'i5', kind:'insert', name:'Hood rear', own:'hood', show:['hood'], c:[107,160,68], cam:[-30,40,480], pose:'down',
  pts:[[8.2,210.75,93],[205.8,210.75,44],[205.8,210.75,93],[8.2,210.75,44]], dir:[0,-1,0], sec:{bore:6.75, boss:12, part:'Hood rear boss'},
  title:'Inserts 17–20: rear bosses for the back plate', way:'From the back, toward the front',
  text:['Turn the hood so its open back faces up.','Press one insert into each of the four corner bosses.'],
  stop:'The back plate itself gets no inserts. Its corner holes only let the screws through.'},
 {id:'i6', kind:'insert', name:'UI posts', own:'front', show:['front'], c:[107,48,62], cam:[-25,42,330], pose:'down',
  pts:[SP(36,101,18.2),SP(178,19,18.2),SP(178,101,18.2),SP(36,19,18.2)], dir:OUT, sec:{bore:6, boss:8, part:'Front panel post'},
  title:'Inserts 21–24: posts on the back of the front panel', way:'From behind, toward the face',
  text:['Lay the front panel face down on a soft, clean cloth.','Press one insert into the end of each of the four posts.'],
  stop:'Use light pressure and stop when flush. The panel face lies directly under these posts.'},

 {id:'s1', kind:'screw', name:'Legs', own:'feet', show:['chassis','feet'], ghost:['chassis'], c:[107,107,8], cam:[-32,20,600], face:[-1,0,0],
  move:[['feet',[0,0,-45]]], pts:[[23,23,-8],[191,191,-8],[191,23,-8],[23,191,-8]], dir:[0,0,1], L:16, head:'pan', nut:12.5, pad:true,
  sec:{layers:[['Rubber foot',3,'pad'],['Leg',5,'part'],['Chassis floor',4,'plastic']], nut:true},
  title:'Legs to chassis', way:'From underneath, nut on the inside', hw:'4 × M3 bolt + washer + nut',
  text:['Do this before any electronics go in. The USB adapter will sit right above the rear left screw.','Put the wide end of each leg against the chassis and the rubber foot on the narrow end.','Push the bolt up through rubber, leg and floor. Hold the washer and nut inside and tighten gently.'],
  stop:'Choose the bolt length after measuring the rubber: 13 mm plus the rubber under the head. M3 × 16 suits 3 mm. The head must sit above the bottom of the rubber, or it will scratch the bench.'},
 {id:'s2', kind:'screw', name:'Main board', own:'board', show:['chassis','feet','board'], c:[111,105,12], cam:[-25,44,400],
  move:[['board',[0,0,55]]], pts:[[58,62,16.1],[163.5,149,16.1],[163.5,62,16.1],[58,149,16.1]], dir:[0,0,-1], L:6, head:'pan', washer:1,
  sec:{layers:[['Insulating washer',.5,'steel'],['Main board',1.6,'pcb']], into:['Short post',6,8]},
  title:'Main board to the short posts', way:'From above, straight down', hw:'4 × M3 × 6 pan head + insulating washer',
  text:['Lower the board with its parts facing up, USB to the left and the thermocouple input to the right.','Start all four screws, then tighten them crosswise.'],
  stop:'No screw head or washer may touch a component or bare copper.'},
 {id:'s3', kind:'screw', name:'Rear terminals', own:'term', show:['rear','term','ports'], c:[128,212,45], cam:[155,20,330],
  move:[['term',[0,45,0]]], pts:[[193.18,219,33],[172.86,219,33],[155.7,219,33],[125.22,219,33],[108.06,219,33],[77.58,219,33]], dir:[0,-1,0], L:12, head:'pan', nut:8,
  sec:{layers:[['Terminal flange',5,'term'],['Back plate',3,'plastic']], nut:true},
  title:'Terminal blocks to the back plate', way:'From outside, nut on the inside', hw:'6 × M3 bolt + nut',
  text:['From outside, left to right, fit Heater, Limits and Motor.','Pass two bolts through each flange. Hold the nuts on the inside while you tighten.'],
  stop:'Measure the real flange before choosing the length: flange + 3 mm plate + 2.4 mm nut + about 1 mm. The CAD model uses a 5 mm flange, which gives M3 × 12.'},
 {id:'s4', kind:'screw', name:'Supply', own:'bar', show:['bar','psu'], c:[130,153,62], cam:[-25,40,360], pose:'down',
  move:[['bar',[0,0,-45]]], pts:[[117.5,150.5,50.5],[172.5,150.5,50.5]], dir:[0,0,1], L:6, head:'pan', washer:1,
  sec:{layers:[['M3 washer',.5,'steel'],['Aluminum bar',3,'steel2']], into:['Supply, own thread',5,14], noInsert:true, reach:2.5},
  title:'Power supply to the aluminum bar', way:'Through the bar into the supply’s own threads', hw:'2 × M3 × 6 pan head + washer',
  text:['Do this on the bench with the supply disconnected and upside down.','Lay the bar across it and use the two center holes, 55 mm apart.','The terminals point left once the supply is upright.'],
  stop:'With a 0.5 mm washer the screw enters the supply 2.5 mm. The limit is 3 mm. A longer screw can damage the electronics inside.'},
 {id:'s5', kind:'screw', name:'Bridge', own:'bar', show:['chassis','feet','board','bar','psu'], ghost:['psu'], c:[122,125,35], cam:[-22,36,420],
  move:[['bar',[0,0,55]],['psu',[0,0,55]]], pts:[[43,139,54],[201,162,54],[201,139,54],[43,162,54]], dir:[0,0,-1], L:8, head:'button',
  sec:{layers:[['Aluminum bar',3,'steel2']], into:['Tall tower',7,12]},
  title:'Bridge to the tall towers', way:'From above, straight down', hw:'4 × M3 × 8 button head',
  text:['Lower the bar with the supply on top. The bar end with holes 10 mm from the edge goes on the left.','Drive the four outer screws down into the towers.'],
  stop:'Check that no wire is trapped under the bar and that nothing on the board touches it.'},
 {id:'s6', kind:'screw', name:'UI board', own:'ui', show:['front','ui'], c:[107,50,60], cam:[-25,42,330], pose:'down',
  move:[['ui',OUT.map(v=>-60*v)]], pts:[SP(36,101,20.3),SP(178,19,20.3),SP(178,101,20.3),SP(36,19,20.3)], dir:OUT, L:6, head:'pan', washer:1,
  sec:{layers:[['Insulating washer',.5,'steel'],['UI board',1.6,'pcb']], into:['Front panel post',6,8]},
  title:'UI board to the front panel', way:'From behind, toward the face', hw:'4 × M3 × 6 pan head + insulating washer',
  text:['Pull the keycaps off first. Lay the panel face down.','Seat the board so the display and all four switches line up with their openings.','Drive the screws, then refit the keycaps from the front.'],
  stop:'Press every key. If one rubs, or the glass touches the frame, loosen the screws and realign.'},
 {id:'s7', kind:'screw', name:'Front panel', own:'front', show:['hood','front','ui'], c:[107,50,66], cam:[-28,32,460],
  move:[['front',[0,-75,-75]],['ui',[0,-75,-75]]], slide:true, pts:[SP(19,91,0),SP(195,31,0),SP(195,91,0),SP(19,31,0)], dir:IN, L:8, head:'button',
  sec:{layers:[['Front panel',3,'plastic']], gap:.25, into:['Hood track',6.25,12]},
  title:'Front panel into the hood', way:'From outside, square to the slope', hw:'4 × M3 × 8 low-profile head',
  text:['Keep the hood off the chassis. Slide the panel up both tracks from the bottom edge until it stops.','Drive the four screws through the face into the tracks.'],
  stop:'The panel should slide by hand. If it catches, look for an insert that sticks out.'},
 {id:'s8', kind:'screw', name:'Back plate', own:'rear', show:['chassis','feet','board','bar','psu','rear','term','ports','hood','front','ui'], c:[107,130,55], cam:[152,20,570],
  move:[['hood',[0,0,90]],['front',[0,0,90]],['ui',[0,0,90]]], pts:[[8.2,214,93],[205.8,214,44],[205.8,214,93],[8.2,214,44]], dir:[0,-1,0], L:8, head:'button',
  sec:{layers:[['Back plate',3,'plastic']], gap:.25, into:['Hood rear boss',6.75,12]},
  title:'Back plate to the hood', way:'From the back, toward the front', hw:'4 × M3 × 8 low-profile head',
  text:['Connect both front links, then lower the hood straight down over the back plate.','Start the four corner screws by hand. Leave them slightly loose until the side screws are in.'],
  stop:'If the hood does not close by hand, lift it and look for a trapped wire.'},
 {id:'s9', kind:'screw', name:'Hood sides', own:'hood', show:['chassis','feet','board','bar','psu','rear','term','ports','hood','front','ui'], c:[107,107,50], cam:[50,16,540], cam2:[-50,16,540],
  pts:[[214,24,29.5],[214,187,29.5],[0,24,29.5],[0,187,29.5]], dirs:[[-1,0,0],[-1,0,0],[1,0,0],[1,0,0]], L:8, head:'button',
  sec:{layers:[['Hood side wall',3,'plastic']], gap:.3, into:['Chassis side tab',6.6,12]},
  title:'Hood to the chassis', way:'From both sides, inward', hw:'4 × M3 × 8 button head',
  text:['Drive two screws into each side near the bottom edge.','Now tighten the four rear screws and these four, a little at a time.'],
  stop:'The seam should be even all round, and the enclosure should sit flat on its four feet.'},
];
for (const s of STEPS) { s.dirs = s.dirs || s.pts.map(() => s.dir); if (s.kind === 'insert') { s.hw = '4 × M3 × 4 mm brass insert'; } }

/* ================= tables ================= */
const esc = s => String(s).replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const fill = (id, rows) => $(id).innerHTML = rows.map(r => '<tr>' + r.map(c => `<td>${esc(c)}</td>`).join('') + '</tr>').join('');
fill('fastTbl', [
 ['M3 × 4 mm brass heat-set insert','24','12 in the chassis, 8 in the hood, 4 in the front panel. Have a few spare for testing.'],
 ['M3 × 6 pan head','10','4 main board, 4 UI board, 2 supply'],
 ['M3 × 8 button head','8','4 bridge, 4 hood sides'],
 ['M3 × 8 low-profile head','8','4 front panel, 4 back plate'],
 ['M3 bolt + nut, length to suit','10 sets','6 terminal flanges, 4 legs'],
 ['M3 washer','14','8 insulating for the boards, 2 supply, 4 legs'],
 ['Screw-on rubber foot','4','Up to 14 mm across, flat top, with a recess for the M3 head'],
]);
fill('printTbl', [
 ['00 Chassis','1','214 × 214 × 51, floor down','Rev15/00-Chassis-X1E-Black.3mf','4 board posts, 4 bridge towers, 4 side tabs, groove for the back plate, 4 leg holes Ø3.4'],
 ['01 Hood','1','214 × 214 × 86.9, roof down','Rev13/01-Hood-X1E-White.3mf','Tracks for the front panel, rear bosses, 14 vents on each side'],
 ['02 Back plate','1','207.4 × 98.7 × 5, face down','Rev18/02-Back-plate.3mf','Openings for all seven rear devices, white lettering. Fit prototype'],
 ['03 Front panel','1','203.4 × 114.3 × 18.2, face down','Rev16/03-Front-panel.3mf','Display bezel, 4 key openings, 4 UI board posts, white and orange artwork'],
 ['04 Legs','4','Ø16 × 5, wide face down','Rev15/04-Legs-4x-X1E-Black.3mf','Bolt-on. TPU versions: Rev15/04-Feet-4x-X1E-TPU.3mf and 04-Feet-4x-H2D-Pro-TPU.3mf'],
 ['Fit check','1','158 × 103 coupon','Rev16/Fit-check-Rev16-H2D-Pro-PLA.3mf','Print first to test the display, keys and UI posts'],
 ['Bridge gauge','1','175 × 40 × 3','Rev16/PSU-bridge-fit-only-H2D-Pro.3mf','Checks the hole positions only. Never use the plastic bridge with power'],
]);
fill('bomTbl', [
 ['IEC C14 inlet with two fuse holders','Bulgin BZV03/Z0000/04','Back plate, X 66, Z 79, next to the supply','48.4 × 34.4','Snap tabs, 3 mm land'],
 ['24 V toggle switch','Littelfuse 5520','Back plate, X 26.5, Z 79, right of the inlet from behind','Ø12.2 trial size','Its own nut'],
 ['USB-C panel adapter','Adafruit 4259','Back plate, lower right from behind','Ø22.2 trial size','Its own nut'],
 ['Cable gland PG7, thermocouple','Hammond 1427NCGPG7LB','Back plate, beside USB','Ø13','Locknut'],
 ['Feed-through, 4 pole × 2','Phoenix 0707264','Back plate, Limits and Motor','23.34 × 12','2 × M3, 30.48 apart'],
 ['Feed-through, 2 pole','Phoenix 0707248','Back plate, Heater','13.18 × 12','2 × M3, 20.32 apart'],
 ['24 V supply','Mean Well LRS-75-24','On the bridge, terminals to the left','','2 × M3 × 6 from below'],
 ['Aluminum flat bar, 175 × 40 × 3','PSU-bridge.dxf, Rev16/PSU-bridge-fabrication.pdf','Across the four towers','6 × Ø3.5','4 × M3 × 8 from above'],
 ['Main board','Main_Board_Discrete_MicroUSB','Short posts, USB to the left','','4 × M3 × 6'],
 ['UI board, display, 4 Cherry MX keys','Front_Panel','Back of the front panel','60 × 45 window','4 × M3 × 6'],
]);
fill('wireTbl', [
 ['IEC inlet to supply','1 L · 2 N · 3 FG from protective earth. Verify how the two fuse holders are wired.'],
 ['Supply to J1','5 +V, then DC protection, then the toggle, then VIN_24V · 4 −V to GND'],
 ['J2 to Motor','MOT_A1 · A2 · B1 · B2'],
 ['J3 to Limits','LIM_X_IN · GND · LIM_Y_IN · GND'],
 ['J6 to Heater','+24V · HEATER_SW'],
 ['J7 through the PG7 gland','TC_P_IN · TC_N_IN. Run the thermocouple wire unbroken.'],
 ['J8 to USB','Adafruit 4259, then the USB-A to Micro-B cable'],
 ['J4 to front J1','3V3 · GND · SCK · MOSI · TFT_CS · TFT_DC'],
 ['J5 to front J2','TFT_RST · TFT_BL · BTN_A · BTN_B · BTN_X · BTN_Y'],
]);
fill('checkTbl', [
 ['Insert diameter','Ø4.1 mm bore, 6 to 7 mm deep','Compare with the insert supplier’s recommended hole. Test on scrap.'],
 ['Rubber foot thickness','3 mm under the head','Measure the foot you bought, then choose the bolt. A bare printed or TPU leg has a straight hole with no recess, so a screw head would touch the bench.'],
 ['Terminal flange thickness','5 mm in the model, giving M3 × 12','Caliper on the Phoenix block before choosing the bolt.'],
 ['Front and rear screw heads','Ø5.8 mm','The head sits on the printed face. Check that it clears the artwork edges and the seam.'],
 ['Supply mounting depth','3 mm maximum','Check the Mean Well drawing for your unit, then measure the screw and washer.'],
 ['Display and keys','0.4 mm glass gap, 17.2 mm key opening','Assemble the real UI board on the fit-check print and press every key.'],
 ['USB and toggle holes','Ø22.2 and Ø12.2','Trial sizes. Test in the printed plate.'],
 ['Inlet to supply','About 7 mm in the model','Fit both with the real insulated terminals, boots and guard. If the wires do not fit without being squeezed, stop and change the layout.'],
 ['USB plug width','17 mm at most','The plug passes the left bridge towers. Half its width comes off a 10.5 mm space, and 2 mm should remain. A wider plug may need a short side exit.'],
 ['Rear left leg screw','Tip below the USB adapter','The adapter barrel sits about 13 mm above the chassis floor there. Leave only one or two threads showing above the nut.'],
]);

/* ================= dimensioned drawings ================= */
const NS = 'http://www.w3.org/2000/svg';
let arrowNo = 0;
function sheet(id, vb) {
  const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', vb.join(' ')); s.setAttribute('role', 'img');
  s.setAttribute('aria-label', $(id).closest('.draw').querySelector('h3').textContent); $(id).append(s);
  const mk = 'ar' + (++arrowNo);
  s.innerHTML = `<defs><marker id="${mk}" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1L10,5L0,9z" style="fill:var(--dim)"/></marker></defs>`;
  const el = (tag, a, t) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; s.append(e); return e; };
  return {
    rect: (x, y, w, h, c, rx = 0) => el('rect', {x, y, width: w, height: h, class: c, rx}),
    circ: (cx, cy, r, c) => el('circle', {cx, cy, r, class: c}),
    poly: (p, c) => el('polygon', {points: p.map(q => q.join(',')).join(' '), class: c}),
    txt: (x, y, t, c = 'lbl', a = 'middle') => el('text', {x, y, class: c, 'text-anchor': a}, t),
    dim(x1, y1, x2, y2, off, label) {
      const L = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / L, ny = (x2 - x1) / L, sg = Math.sign(off);
      const a = [x1 + nx * off, y1 + ny * off], b = [x2 + nx * off, y2 + ny * off];
      for (const [p, q] of [[[x1, y1], a], [[x2, y2], b]]) el('line', {x1: p[0], y1: p[1], x2: q[0] + nx * 2 * sg, y2: q[1] + ny * 2 * sg, class: 'dl'});
      el('line', {x1: a[0], y1: a[1], x2: b[0], y2: b[1], class: 'dl', 'marker-start': `url(#${mk})`, 'marker-end': `url(#${mk})`});
      let g = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI; if (g > 90) g -= 180; if (g <= -90) g += 180;
      const mx = (a[0] + b[0]) / 2 + nx * sg * 4, my = (a[1] + b[1]) / 2 + ny * sg * 4;
      el('text', {x: mx, y: my, class: 'dt', 'text-anchor': 'middle', 'dominant-baseline': 'middle', transform: `rotate(${g} ${mx} ${my})`}, label);
    }};
}
{ // A: side section, SVG y = -z
  const d = sheet('svgSide', [-22, -128, 262, 156]), q = (s, dep) => { const p = SP(0, s, dep); return [p[1], -p[2]]; };
  d.poly([[0,0],[214,0],[214,-22.8],[0,-22.8]], 'fill-wall');
  d.poly([[0,-23.1],[0,-25.1],[84.85,-110],[214,-110],[214,-23.1]], 'o');
  d.rect(4, -20, 206, 16, 'fill-cut');
  for (const y of [23, 191]) d.poly([[y-8,0],[y+8,0],[y+7,5],[y-7,5]], 'fill-wall');
  for (const y of [62, 149]) { d.rect(y-4, -14, 8, 10, 'fill-wall'); d.rect(y-2.3, -14, 4.6, 4, 'ins'); }
  d.rect(58, -15.6, 95, 1.6, 'fill-pcb');
  for (const y of [139, 162]) { d.rect(y-5, -51, 10, 47, 'o2'); d.rect(y-2.3, -51, 4.6, 4, 'ins'); }
  d.rect(130.5, -54, 40, 3, 'fill-psu'); d.rect(105, -84, 97, 30, 'fill-psu');
  d.rect(209, -106.7, 5, 98.7, 'fill-wall');
  d.poly([q(0.4,0),q(114.7,0),q(114.7,3),q(0.4,3)], 'fill-wall');
  d.poly([q(15,18.2),q(105,18.2),q(105,19.8),q(15,19.8)], 'fill-pcb');
  for (const s of [19, 101]) d.poly([q(s-4,3),q(s+4,3),q(s+4,18.2),q(s-4,18.2)], 'o2');
  for (const s of [19, 101]) d.poly([q(s-2.3,14.2),q(s+2.3,14.2),q(s+2.3,18.2),q(s-2.3,18.2)], 'ins');
  for (const z of [44, 93]) d.rect(206.75, -z-2.3, 4, 4.6, 'ins');
  d.txt(153, -66, 'LRS-75-24'); d.txt(105, -9, 'main board'); d.txt(92, -62, 'UI board'); d.txt(17, -56, '45°', 'dt');
  d.dim(0, 5, 214, 5, 10, '214'); d.dim(214, 0, 214, -110, 12, '110'); d.dim(84.85, -110, 214, -110, -8, '129.2');
  d.dim(0, 0, 0, -22.8, -10, '22.8');
}
{ // B: front panel, true shape, SVG y = -s
  const d = sheet('svgFace', [-8, -136, 232, 156]);
  d.rect(5.3, -114.7, 203.4, 114.3, 'fill-wall', 1); d.rect(32, -105, 150, 90, 'hid');
  d.rect(75.4, -80.5, 60, 45, 'fill-cut'); d.txt(105.4, -57, 'display 60 × 45');
  for (const [x, s, t] of [[50.3,72.725,'START/STOP'],[50.3,41.775,'SET/HOME'],[166.65,72.725,'+ / CAL'],[166.65,41.775,'−']]) { d.rect(x-9.2, -s-9.2, 18.4, 18.4, 'fill-cut', .7); d.txt(x, -s+14.5, t); }
  for (const x of [19, 195]) for (const s of [31, 91]) d.circ(x, -s, 1.75, 'fill-cut');
  for (const x of [36, 178]) for (const s of [19, 101]) { d.circ(x, -s, 4, 'hid'); d.circ(x, -s, 2.05, 'ins'); }
  d.dim(5.3, -0.4, 208.7, -0.4, 10, '203.4'); d.dim(5.3, -114.7, 5.3, -0.4, 7, '114.3');
  d.dim(19, -114.7, 195, -114.7, -9, 'screws 176'); d.dim(195, -91, 195, -31, -19, '60');
  d.txt(107, -108, 'UI board outline dashed'); d.dim(36, -19, 178, -19, 9, 'posts 142');
}
{ // C: back plate from behind, x mirrored
  const d = sheet('svgRear', [-8, -124, 232, 144]), X = x => 214 - x;
  d.rect(3.3, -106.7, 207.4, 98.7, 'fill-wall', 1);
  d.rect(X(66)-24.2, -79-17.2, 48.4, 34.4, 'fill-cut'); d.txt(X(66), -77, 'IEC 48.4 × 34.4');
  d.circ(X(26.5), -79, 6.1, 'fill-cut'); d.txt(X(26.5), -89, '24 V Ø12.2');
  for (const [x, w, t] of [[183.02,13.18,'Heater'],[140.46,23.34,'Limits'],[92.82,23.34,'Motor']]) { d.rect(X(x)-w/2, -34, w, 12, 'fill-cut'); for (const k of [-1,1]) d.circ(X(x)+k*(w+7.14)/2, -33, 1.6, 'fill-cut'); d.txt(X(x), -42, t); d.txt(X(x), -13, `${w} × 12`, 'dt'); }
  d.circ(X(56.5), -28, 6.5, 'fill-cut'); d.txt(X(56.5), -42, 'TC Ø13'); d.circ(X(26.5), -28, 11.1, 'fill-cut'); d.txt(X(26.5), -42, 'USB Ø22.2');
  for (const x of [8.2, 205.8]) for (const z of [44, 93]) d.circ(X(x), -z, 1.75, 'fill-cut');
  d.dim(3.3, -8, 210.7, -8, 11, '207.4'); d.dim(8.2, -106.7, 205.8, -106.7, -7, 'screws 197.6'); d.dim(8.2, -93, 8.2, -44, -10, '49');
}
{ // D: chassis from above, SVG y = -y
  const d = sheet('svgTop', [-22, -232, 262, 254]);
  d.rect(0, -214, 214, 214, 'fill-wall', 3); d.rect(3, -211, 208, 208, 'fill-cut', 2);
  d.rect(54, -153, 113.5, 95, 'fill-pcb', 2); d.rect(33, -170.5, 175, 40, 'hid'); d.rect(97, -202, 99, 97, 'hid');
  for (const [x, y] of [[23,23],[191,23],[23,191],[191,191]]) { d.circ(x, -y, 8, 'hid'); d.circ(x, -y, 1.7, 'o'); }
  for (const [x, y] of [[58,62],[163.5,62],[58,149],[163.5,149],[43,139],[43,162],[201,139],[201,162]]) d.circ(x, -y, 2.6, 'ins');
  for (const [x, y] of [[3.3,24],[3.3,187],[206.7,24],[206.7,187]]) d.rect(x, -y-2.3, 4, 4.6, 'ins');
  d.txt(110, -92, 'main board').setAttribute('style', 'fill:#fff'); d.txt(147, -188, 'supply'); d.txt(70, -174, 'bridge'); d.txt(107, -8, 'front');
  d.txt(23, -34, 'leg Ø3.4');
  d.dim(0, 0, 214, 0, 11, '214'); d.dim(23, -23, 191, -23, 0.01, ''); d.txt(107, -27, 'legs 168', 'dt');
  d.dim(58, -62, 163.5, -62, 8, '105.5'); d.dim(214, 0, 214, -214, 11, '214'); d.dim(0, -139, 0, -162, -8, '23'); d.dim(43, -162, 201, -162, -54, 'towers 158');
}

/* ================= cross-section, 1 unit = 1 mm ================= */
const COL = {plastic:'var(--plastic)', part:'var(--part)', pcb:'var(--p-pcb)', steel:'var(--steel)', steel2:'var(--p-psu)', term:'var(--p-term)', pad:'var(--ink-2)'};
const box = (x, y, w, h, c, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" stroke="var(--ink)" stroke-width=".12" ${extra}/>`;
const split = (y, h, half, hole, c) => box(-half, y, half - hole, h, c) + box(hole, y, half - hole, h, c);
const lead = (y, t, cls = '', ty = y) => `<path d="M9.4 ${y}L11.4 ${ty}" stroke="var(--ink-2)" stroke-width=".12" fill="none"/><text x="11.9" y="${ty + .5}" class="${cls}">${t}</text>`;
const vdim = (y1, y2, t) => `<path d="M-9.9 ${y1}h1.2M-9.9 ${y2}h1.2M-9.3 ${y1}V${y2}" stroke="var(--dim)" stroke-width=".14"/><text class="d" x="-9.9" y="${(y1 + y2) / 2}" transform="rotate(-90 -9.9 ${(y1 + y2) / 2})" text-anchor="middle">${t}</text>`;
const brass = y => { let k = ''; for (let i = 0; i < 6; i++) k += `M-2.3 ${y + .3 + i * .62}l.9 .4M1.4 ${y + .3 + i * .62}l.9 .4`; return box(-2.3, y, 1, 4, 'var(--brass)') + box(1.3, y, 1, 4, 'var(--brass)') + box(-1.3, y, 2.6, 4, 'var(--brass)', 'opacity=".45"') + `<path d="${k}" stroke="var(--ink)" stroke-width=".12"/>`; };
function screwSvg(L, head) {
  let t = ''; for (let y = .4; y < L - .2; y += .5) t += `M-1.5 ${y + .2}L1.5 ${y - .1}`;
  const h = head === 'pan' ? '<path d="M-2.8 0V-1.2Q-2.8 -2 -2 -2H2Q2.8 -2 2.8 -1.2V0Z"' : '<path d="M-2.85 0Q-2.5 -1.65 -1 -1.65H1Q2.5 -1.65 2.85 0Z"';
  return h + ' fill="var(--steel)" stroke="var(--ink)" stroke-width=".14"/>' + box(-1, -1.7, 2, 1.1, 'var(--ink)') + box(-1.5, 0, 3, L, 'var(--steel)') + `<path d="${t}" stroke="var(--ink)" stroke-width=".1"/>`;
}
let secStep = null;
function drawSection(s) {
  secStep = s; let a = '', y0;
  if (s.kind === 'insert') {
    const b = s.sec.bore, half = Math.min(8.4, s.sec.boss / 2 + (s.sec.boss > 8 ? 2.4 : 0));
    a = split(0, b, half, 2.05, 'var(--plastic)') + box(-half, b, half * 2, 3.4, 'var(--plastic)');
    a += `<path d="M${half} ${b + 1.6}L11.4 ${b + 1.6}" stroke="var(--ink-2)" stroke-width=".12"/><text x="11.9" y="${b + 2.1}">${s.sec.part}</text>` + vdim(0, b, `bore ${b}`);
    a += `<path d="M-8.4 0H8.4" stroke="var(--dim)" stroke-width=".12" stroke-dasharray=".6 .4"/><text x="11.9" y=".5" class="d">stop flush here</text>`;
    a += `<g id="mv">${brass(0)}<text x="4" y="2.6" style="display:none"></text></g><g id="tool"><path d="M-1.2 1.6L-1.2 -.1H-2.2V-6L-3 -8V-20H3V-8L2.2 -6V-.1H1.2V1.6Z" fill="var(--steel)" stroke="var(--ink)" stroke-width=".14"/></g><circle id="hot" r="4.2" cy="2" fill="var(--dim)" opacity="0"/>`;
    a += `<text x="11.9" y="${b + 5.2}" class="d">M3 × 4 mm insert</text><text x="11.9" y="-9">Hot insert tip</text>`;
    y0 = -17;
  } else {
    let y = 0; const lab = [];
    for (const [n, t, c] of s.sec.layers) { a += split(y, t, t < 1 ? 3.4 : 8.4, t < 1 ? 1.6 : 1.75, COL[c]); lab.push([y + t / 2, `${n}${n.includes('flange') || n.includes('Rubber') ? ', measure' : ' ' + t}`, t < 1 ? 3.4 : 8.4]); y += t; }
    if (s.sec.gap) { lab.push([y + s.sec.gap / 2, `Clearance ${s.sec.gap}`, 8.4]); y += s.sec.gap; }
    if (s.sec.into) {
      const [n, b] = s.sec.into;
      a += split(y, b, 8.4, s.sec.noInsert ? 1.5 : 2.05, s.sec.noInsert ? 'var(--p-psu)' : 'var(--plastic)') + (s.sec.noInsert ? '' : box(-8.4, y + b, 16.8, 2, 'var(--plastic)') + brass(y));
      if (s.sec.noInsert) { a += vdim(y, y + s.sec.reach, `${s.sec.reach} in`); lab.push([y + 3, n, 8.4]); }
      else { lab.push([y + 1.6, 'Brass insert 4', 2.3], [y + b, n, 8.4]); a += vdim(0, s.L, `M3 × ${s.L}`); }
    } else {
      const nutY = y + (s.id === 's1' ? .5 : 0);
      a += `<g id="nut">${s.id === 's1' ? split(y, .5, 3.4, 1.6, 'var(--steel)') : ''}${split(nutY, 2.4, 3, 1.5, 'var(--steel)')}</g>`;
      lab.push([nutY + 1.2, s.id === 's1' ? 'Washer and nut' : 'Nut 2.4', 3]); a += vdim(0, s.L, s.id === 's1' ? 'M3 × 16 shown' : 'M3 × 12 shown');
    }
    let last = -9; for (const [ly, t, hx] of lab) { const ty = Math.max(ly, last + 2.1); last = ty; a += `<path d="M${hx} ${ly}L11.4 ${ty}" stroke="var(--ink-2)" stroke-width=".12" fill="none"/><text x="11.9" y="${ty + .5}">${t}</text>`; }
    a += `<g id="mv">${screwSvg(s.L, s.head)}</g><path id="turn" d="M-3.6 -4.2A3.8 1.3 0 1 0 3.2 -4.6M3.2 -4.6l.2 1.3M3.2 -4.6l-1.4 -.1" fill="none" stroke="var(--dim)" stroke-width=".25" opacity="0"/>`;
  }
  $('sec').innerHTML = a;
  $('sec').setAttribute('aria-label', `Cross-section: ${s.title}. ${s.hw}.`);
}
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => x * x * (3 - 2 * x);
const seg = (p, a, b) => ease(clamp((p - a) / (b - a)));
// p runs 0..1 for one insert or screw. Approach, drive, tool leaves.
function pose1(s, p) {
  if (s.kind === 'insert') return {hw: -(1 - seg(p, 0, .25)) * 34 - 4 * (1 - seg(p, .32, .74)), tool: -seg(p, .8, 1) * 40, heat: seg(p, .26, .36) * (1 - seg(p, .74, .9)), turn: 0, nut: 0};
  const n = s.nut ? .62 : .8;
  const app = seg(p, 0, .25), dr = clamp((p - .28) / (n - .28));
  return {hw: -(1 - app) * 40 - s.L * (1 - dr), tool: -seg(p, .84, 1) * 45, heat: 0, turn: dr, nut: s.nut ? 1 - seg(p, .6, .82) : 0};
}
function moveSection(p) {
  const s = secStep, q = pose1(s, p), mv = $('mv');
  mv.setAttribute('transform', `translate(0 ${Math.max(q.hw, -26)})`);
  if (s.kind === 'insert') { $('tool').setAttribute('transform', `translate(0 ${Math.max(q.hw + q.tool, -30)})`); $('hot').setAttribute('opacity', q.heat * .28); }
  else { $('turn').setAttribute('opacity', q.turn > 0 && q.turn < 1 ? 1 : 0); $('turn').setAttribute('transform', `translate(0 ${q.hw})`); if ($('nut')) $('nut').setAttribute('transform', `translate(0 ${q.nut * 14})`); }
}

/* ================= step menu and text ================= */
let cur = 0, t = 0, playing = !matchMedia('(prefers-reduced-motion: reduce)').matches, loop = false, slow = false, userView = false;
const btn = i => `<button type="button" data-step="${i}" aria-pressed="false"><b>${i + 1}</b>${STEPS[i].name}</button>`;
$('phase').innerHTML = `<div><h3>First, inserts into bare prints</h3><div>${STEPS.map((s, i) => s.kind === 'insert' ? btn(i) : '').join('')}</div></div><div><h3>Then, screws in assembly order</h3><div>${STEPS.map((s, i) => s.kind === 'screw' ? btn(i) : '').join('')}</div></div>`;
const PRE = s => s.move ? 2.2 : .8, EACH = s => s.kind === 'insert' ? 3.2 : s.nut ? 3 : 2.4, HOLD = 1.8;
const dur = s => PRE(s) + EACH(s) * s.pts.length + HOLD;
let onStep = () => {};
function go(i, start = true) {
  cur = (i + STEPS.length) % STEPS.length; const s = STEPS[cur]; t = 0; userView = false;
  $('gTitle').textContent = s.title; $('gDir').textContent = s.way; $('gHw').textContent = s.hw;
  $('gDo').innerHTML = s.text.map(x => `<li>${esc(x)}</li>`).join(''); $('gStop').textContent = s.stop;
  document.querySelectorAll('[data-step]').forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.step === cur)));
  drawSection(s); $('pins').innerHTML = s.pts.map((_, k) => `<div class="pin">${k + 1}</div>`).join('');
  if (start) setPlay(true); onStep(s); frame2D();
}
function setPlay(v) { playing = v; $('gPlay').textContent = v ? 'Pause' : 'Play'; }
const state = () => { const s = STEPS[cur], u = (t - PRE(s)) / EACH(s), k = clamp(Math.floor(u), 0, s.pts.length - 1); return {s, k, p: clamp(u - k), pre: seg(t, .3, PRE(s) - .2)}; };
function frame2D() { const {p} = state(); moveSection(p); $('gScrub').value = Math.round(1000 * t / dur(STEPS[cur])); }
$('phase').onclick = e => { const b = e.target.closest('[data-step]'); if (b) go(+b.dataset.step); };
$('gPrev').onclick = () => go(cur - 1); $('gNext').onclick = () => go(cur + 1);
$('gPlay').onclick = () => { if (!playing && t >= dur(STEPS[cur]) - .05) t = 0; setPlay(!playing); };
$('gScrub').oninput = e => { setPlay(false); t = dur(STEPS[cur]) * e.target.value / 1000; frame2D(); };
$('gLoop').onclick = e => { loop = !loop; e.currentTarget.setAttribute('aria-pressed', loop); };
$('gSlow').onclick = e => { slow = !slow; e.currentTarget.setAttribute('aria-pressed', slow); };
$('gView').onclick = () => { userView = false; };
go(0, playing); setPlay(playing);
let seen = false;
// Draw only while something moves: the animation, a drag, or the 70 frames after an input.
let awake = 120; const wake = () => { awake = 70; };
for (const n of ['pointerdown', 'pointermove', 'input', 'click', 'keydown', 'resize']) addEventListener(n, wake, true);
function tick(dt) {
  if (!playing || !seen) return; t += dt * (slow ? .5 : 1);
  if (t >= dur(STEPS[cur])) { if (loop) t = 0; else if (cur === STEPS.length - 1) { t = dur(STEPS[cur]); setPlay(false); } else return go(cur + 1); }
  frame2D();
}
new IntersectionObserver(e => { seen = e[0].isIntersecting; }, {threshold: .25}).observe($('v2'));

/* ================= 3D ================= */
const PARTS = {hood:['Hood',0xdde2e3], front:['Front panel',0x2a2e31], ui:['UI board, display, keys',0x1f7a52], psu:['Power supply',0xb4bcc1], bar:['Aluminum bridge',0xd5dadd], board:['Main board',0x1f7a52],
  rear:['Back plate',0x2a2e31], term:['Terminal blocks',0x3faa6b], ports:['Inlet, switch, gland, USB',0x4a5359], chassis:['Chassis',0x474e53], feet:['Legs',0x30363a]};
async function start3D() {
  if (!window.THREE || !THREE.OrbitControls) throw Error('3D library did not load');
  const get = f => fetch(f).then(r => { if (!r.ok) throw Error(f); return r.json(); });
  const [model, art] = await Promise.all([get('model.json'), get('art.json')]);
  const bytes = (s, T) => new T(Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer);
  // Smooth only across shallow angles, so CAD edges stay crisp.
  function geometry(r) {
    const v = bytes(r.v, Int16Array), f = bytes(r.f, Uint16Array), n = f.length, pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), at = new Map();
    const fn = new Float32Array(n), face = [], body = [];
    for (let i = 0; i < n; i++) for (let h = 0; h < 3; h++) pos[i * 3 + h] = v[f[i] * 3 + h] / 100;
    for (let i = 0; i < n; i += 3) {
      const a = i * 3, u = [0,1,2].map(h => pos[a + 3 + h] - pos[a + h]), w = [0,1,2].map(h => pos[a + 6 + h] - pos[a + h]);
      const c = [u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]];
      for (let h = 0; h < 3; h++) fn[i + h] = c[h];
      for (let k = 0; k < 3; k++) { const key = [0,1,2].map(h => v[f[i + k] * 3 + h]).join(); (at.get(key) || at.set(key, []).get(key)).push(i); }
      const on = r.key === 'front' ? k => Math.abs(pos[k*3+2] - pos[k*3+1] - 25.147) < .03 : r.key === 'rear' ? k => Math.abs(pos[k*3+1] - 214) < .02 : null;
      (on && on(i) && on(i+1) && on(i+2) ? face : body).push(i, i + 1, i + 2);
    }
    for (let i = 0; i < n; i++) {
      const b = i - i % 3, m = [fn[b], fn[b+1], fn[b+2]], ml = Math.hypot(...m) || 1, o = [0,0,0];
      for (const g of at.get([0,1,2].map(h => v[f[i] * 3 + h]).join())) { const q = [fn[g], fn[g+1], fn[g+2]], ql = Math.hypot(...q) || 1; if ((q[0]*m[0]+q[1]*m[1]+q[2]*m[2]) / ql / ml > .82) for (let h = 0; h < 3; h++) o[h] += q[h]; }
      const ol = Math.hypot(...o) || 1; for (let h = 0; h < 3; h++) nor[i*3+h] = o[h] / ol;
      const x = pos[i*3], y = pos[i*3+1], z = pos[i*3+2];
      if (r.key === 'front') { uv[i*2] = x / 214; uv[i*2+1] = y * Math.SQRT2 / 120; } else { uv[i*2] = 1 - x / 214; uv[i*2+1] = z / 110; }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    g.setIndex([...body, ...face]); g.addGroup(0, body.length, 0); if (face.length) g.addGroup(body.length, face.length, 1);
    return g;
  }
  const meshes = model.map(r => ({key: r.key, name: r.name, geo: geometry(r)}));
  for (const m of meshes) m.edges = ['ports', 'front'].includes(m.key) ? null : new THREE.EdgesGeometry(m.geo, 32);
  const pictures = {};
  await Promise.all(art.map(a => new Promise(done => {
    const h = a.key === 'front' ? 120 : 110, c = document.createElement('canvas'), im = new Image(); c.width = 2048; c.height = Math.round(2048 * h / 214);
    const g = c.getContext('2d'); g.fillStyle = '#2a2e31'; g.fillRect(0, 0, c.width, c.height); pictures[a.key] = c;
    im.onload = () => { g.drawImage(im, 0, 0, c.width, c.height); done(); }; im.onerror = done;
    im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${c.width}" height="${c.height}" viewBox="0 0 214 ${h}">${a.svg}</svg>`);
  })));

  /* hardware shapes: local +Y points back along the screw, origin at the seat */
  const V2 = (x, y) => new THREE.Vector2(x, y);
  const lathe = (pts, n = 24) => new THREE.LatheGeometry(pts.map(p => V2(...p)), n);
  const HW = {insert: (() => { const p = [[1.3,-4],[2.1,-4]]; for (let y = -3.7; y < -.4; y += .6) p.push([2.3, y], [2.05, y + .3]); p.push([2.3, 0], [1.3, 0], [1.3, -4]); return lathe(p); })(),
    nut: new THREE.CylinderGeometry(3.1, 3.1, 2.4, 6), washer: lathe([[1.6,0],[3.4,0],[3.4,.5],[1.6,.5],[1.6,0]]),
    pad: lathe([[1.7,0],[7,0],[7,-5.6],[6.4,-6],[3.6,-6],[3.6,-3],[1.7,-3],[1.7,0]], 32)};
  const thread = L => { const p = [[0,-L],[1.1,-L]]; for (let y = -L + .3; y < -.3; y += .5) p.push([1.5, y], [1.22, y + .25]); p.push([1.5, 0]); return lathe(p, 14); };
  const headG = {pan: lathe([[0,.9],[1.15,.9],[1.15,2],[2.1,2],[2.8,1.3],[2.8,0],[0,0]]), button: lathe([[0,.6],[1.15,.6],[1.15,1.65],[1.5,1.6],[2.4,1],[2.85,0],[0,0]])};
  const threads = {}; const hexG = new THREE.CylinderGeometry(1.15, 1.15, .1, 6);

  function world(host) {
    const renderer = new THREE.WebGLRenderer({antialias: true, alpha: true}); renderer.setPixelRatio(Math.min(2, devicePixelRatio || 1)); renderer.outputEncoding = THREE.sRGBEncoding; host.prepend(renderer.domElement);
    const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 1, 5, 4000), ctl = new THREE.OrbitControls(cam, renderer.domElement);
    ctl.enableZoom = false; ctl.enablePan = false; ctl.enableDamping = true; renderer.domElement.style.touchAction = 'pan-y';
    scene.add(new THREE.HemisphereLight(0xffffff, 0x8f9aa0, .66), cam); const key = new THREE.DirectionalLight(0xffffff, .5); key.position.set(-180, 260, 120); cam.add(key);
    const pivot = new THREE.Group(), root = new THREE.Group(); scene.add(pivot); pivot.add(root); root.rotation.x = -Math.PI / 2;
    const center = c => root.position.set(-c[0], -c[2], c[1]);
    const mat = (c, o = {}) => { const m = new THREE.MeshStandardMaterial({color: new THREE.Color(c).convertSRGBToLinear(), roughness: .72, metalness: .02, side: THREE.DoubleSide, ...o}); return m; };
    const line = new THREE.LineBasicMaterial({color: 0x0b1114, transparent: true, opacity: .38}), pale = new THREE.LineBasicMaterial({color: 0xaebbc0, transparent: true, opacity: .4});
    const parts = {};
    for (const k in PARTS) { const g = new THREE.Group(); g.userData.mats = []; parts[k] = g; root.add(g); }
    const special = {'Visible display':0x16384b, 'MSP2807 outline':0xa33a2c, Key:0x59646b, 'IEC module':0x33393d, 'DC switch':0xaab3b8};
    for (const m of meshes) {
      const sp = Object.keys(special).find(s => m.name.startsWith(s)), a = mat(sp ? special[sp] : PARTS[m.key][1], m.key === 'bar' || m.key === 'psu' ? {metalness: .25, roughness: .5} : {}), ms = [a];
      if (pictures[m.key]) { const tex = new THREE.CanvasTexture(pictures[m.key]); tex.encoding = THREE.sRGBEncoding; tex.anisotropy = 8; ms.push(mat(0xffffff, {map: tex})); }
      parts[m.key].userData.mats.push(...ms); parts[m.key].add(new THREE.Mesh(m.geo, ms));
      if (m.edges) parts[m.key].add(new THREE.LineSegments(m.edges, ['chassis','front','rear','feet','ports'].includes(m.key) ? pale : line));
    }
    const hdr = mat(0x3faa6b), solid = (g, x0, x1, y0, y1, z0, z1, m) => { const b = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), m); b.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); g.add(b); return b; };
    for (const [a, b, c, d] of [[8.1,21.3,0,13.4],[32.5,55.9,0,13.4],[56.9,80.3,0,13.4],[83.9,97.1,0,13.4],[21.6,55.1,81.7,95],[55.7,89.2,81.7,95],[100.2,113.5,65.9,79.1]]) solid(parts.board, 54 + a, 54 + b, 153 - d, 153 - c, 15.6, 27.6, hdr);
    solid(parts.board, 53, 59.2, 101.8, 110.1, 15.6, 18.6, mat(0xaab4ba, {metalness: .5, roughness: .4}));
    for (const a of [42.6, 78.6]) { const m = new THREE.Mesh(new THREE.BoxGeometry(33.5, 13.4, 12), hdr); m.position.set(...SP(32 + a + 16.75, 98.3, 25.8)); m.rotation.x = Math.PI / 4; parts.ui.add(m); }
    const M = {brass: mat(0xd79a2b, {metalness: .55, roughness: .38}), steel: mat(0xaab4ba, {metalness: .6, roughness: .35}), dark: mat(0x14191c), rubber: mat(0x23282b, {roughness: .95}), white: mat(0xe8e4d8), hot: mat(0xd79a2b, {metalness: .3, roughness: .4, emissive: 0xff4a10, emissiveIntensity: 0})};
    const UP = new THREE.Vector3(0, 1, 0), items = STEPS.map(s => s.pts.map((pt, i) => {
      const g = new THREE.Group(), d = new THREE.Vector3(...s.dirs[i]), mv = new THREE.Group(), spin = new THREE.Group(); g.position.set(...pt); g.quaternion.setFromUnitVectors(UP, d.clone().negate()); g.add(mv); mv.add(spin);
      let nut = null;
      if (s.kind === 'insert') spin.add(new THREE.Mesh(HW.insert, M.brass));
      else {
        threads[s.L] = threads[s.L] || thread(s.L); spin.add(new THREE.Mesh(threads[s.L], M.steel), new THREE.Mesh(headG[s.head], M.steel)); const h = new THREE.Mesh(hexG, M.dark); h.position.y = .95; spin.add(h);
        if (s.washer) { const w = new THREE.Mesh(HW.washer, M.steel); w.position.y = -.5; g.add(w); }
        if (s.pad) { const p = new THREE.Mesh(HW.pad, M.rubber); p.position.y = -3; p.position.y += 0; g.add(p); }
        if (s.nut) { nut = new THREE.Group(); const n = new THREE.Mesh(HW.nut, M.steel); n.position.y = -s.nut - 1.2; nut.add(n); if (s.pad) { const w = new THREE.Mesh(HW.washer, M.steel); w.position.y = -s.nut; nut.add(w); } g.add(nut); }
      }
      parts[s.own].add(g); return {g, mv, spin, nut, mesh: spin.children[0]};
    }));
    const fade = (k, o) => { const g = parts[k]; for (const m of g.userData.mats) { m.transparent = o < 1; m.opacity = o; m.depthWrite = o > .9; } g.visible = o > 0; };
    let zoom = 1;
    const place = (az, el, dist) => { const a = az * Math.PI / 180, e = el * Math.PI / 180, r = dist * zoom * Math.max(1, 1.25 / cam.aspect); return new THREE.Vector3(Math.sin(a) * Math.cos(e) * r, Math.sin(e) * r, Math.cos(a) * Math.cos(e) * r); };
    const size = () => { const w = host.clientWidth, h = host.clientHeight; if (!w || !h) return; wake(); renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); };
    const sizer = new ResizeObserver(size); sizer.observe(host); size();
    const w = {renderer, scene, cam, ctl, pivot, root, center, parts, items, M, mat, fade, place, visible: true, setZoom: z => zoom = z, getZoom: () => zoom};
    const watch = new IntersectionObserver(e => { w.visible = e[0].isIntersecting; wake(); }); watch.observe(host);
    return w;
  }

  /* ---- 01 model viewer ---- */
  const A = world($('v1')); $('v1').querySelector('.msg').remove(); A.center([107, 107, 52]);
  const SPREAD = {hood:[0,0,130], front:[0,-85,45], ui:[0,-45,85], psu:[0,0,85], bar:[0,0,50], board:[0,0,25], rear:[0,75,0], term:[0,110,0], ports:[0,110,0], chassis:[0,0,0], feet:[0,0,-35]};
  let hoodMode = 'solid', hi = null, view = [-35, 24, 570];
  const look = () => { let o = view[2] * (1 + $('explode').value / 100 * .62); A.cam.position.copy(A.place(view[0], view[1], o)); A.ctl.target.set(0, $('explode').value / 100 * 38, 0); A.cam.position.y += A.ctl.target.y; A.ctl.update(); };
  const paint = () => { for (const k in PARTS) { let o = 1; if (['hood','front'].includes(k)) o = hoodMode === 'ghost' ? .2 : hoodMode === 'off' ? 0 : 1; if (k === 'ui' && hoodMode === 'off') o = 0; if (hi && k !== hi) o = Math.min(o, .12); if (k === hi) o = 1; A.fade(k, o); } };
  const VIEWS = {'Front ¾':[-35,24,570], Front:[0,12,570], Side:[90,8,570], Rear:[180,10,570], Top:[0,89,570], Underside:[-25,-52,570]};
  $('views').innerHTML = Object.keys(VIEWS).map(v => `<button type="button">${v}</button>`).join('');
  $('views').onclick = e => { const v = VIEWS[e.target.textContent]; if (v) { view = v; look(); } };
  const scaleView = f => { const d = A.cam.position.clone().sub(A.ctl.target).multiplyScalar(f); if (d.length() > 160 && d.length() < 1500) { A.cam.position.copy(A.ctl.target).add(d); view = [view[0], view[1], view[2] * f]; } };
  $('zin').onclick = () => scaleView(.8); $('zout').onclick = () => scaleView(1.25);
  let lastE = 0;
  $('explode').oninput = e => { const x = e.target.value / 100; $('explodeOut').textContent = e.target.value + '%'; for (const k in SPREAD) A.parts[k].position.set(...SPREAD[k].map(v => v * x));
    const off = A.cam.position.clone().sub(A.ctl.target).multiplyScalar((1 + x * .62) / (1 + lastE * .62)); lastE = x; A.ctl.target.set(0, x * 38, 0); A.cam.position.copy(A.ctl.target).add(off); };
  $('hoodSeg').onclick = e => { const b = e.target.closest('[data-hood]'); if (!b) return; hoodMode = b.dataset.hood; $('hoodSeg').querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); paint(); };
  $('legend').innerHTML = Object.entries(PARTS).map(([k, [n, c]]) => `<button type="button" data-k="${k}" aria-pressed="false"><span class="sw" style="background:#${c.toString(16).padStart(6, '0')}"></span>${n}</button>`).join('');
  $('legend').onclick = e => { const b = e.target.closest('[data-k]'); if (!b) return; hi = hi === b.dataset.k ? null : b.dataset.k; $('legend').querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x.dataset.k === hi)); paint(); };
  look(); paint();

  /* ---- 02 fastening guide ---- */
  const B = world($('v2')), G = new THREE.Group(); // tools live in the active item's frame
  const iron = new THREE.Group(), driver = new THREE.Group(), tube = (r1, r2, h, y, m, n = 20) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, n), m); c.position.y = y + h / 2; return c; };
  const orange = B.mat(0xe56b20), blue = B.mat(0x2f5f7a);
  iron.add(tube(2.2, 2.2, 6, 0, B.M.steel), tube(4, 2.4, 5, 6, B.M.steel), tube(4, 4, 24, 11, B.M.steel), tube(8, 6, 6, 35, blue), tube(7, 7, 46, 41, blue));
  driver.add(tube(1.1, 1.1, 34, .9, B.M.steel, 6), tube(6, 3, 5, 34, orange), tube(6.5, 6.5, 32, 39, orange, 8), tube(4, 6.5, 4, 71, orange, 8));
  const ring = new THREE.Mesh(new THREE.TorusGeometry(6, .55, 8, 40), new THREE.MeshBasicMaterial({color: 0xe0561f})); ring.rotation.x = Math.PI / 2; G.add(iron, driver, ring);
  B.ctl.addEventListener('start', () => { userView = true; });
  const goalQ = new THREE.Quaternion(), toThree = d => new THREE.Vector3(d[0], d[2], -d[1]), DOWN = new THREE.Vector3(0, -1, 0);
  let fresh = true, lastK = -1;
  onStep = s => {
    fresh = true; B.center(s.c);
    for (const k in PARTS) B.fade(k, !s.show.includes(k) ? 0 : (s.ghost || []).includes(k) ? .3 : 1);
  };
  onStep(STEPS[cur]);
  const tmp = new THREE.Vector3(), out = new THREE.Vector3(), aim = new THREE.Vector3();
  function guide(dt) {
    const {s, k, p, pre} = state();
    for (const key in PARTS) B.parts[key].position.set(0, 0, 0);
    if (s.move) for (const [key, off] of s.move) B.parts[key].position.set(...off.map(v => v * (1 - pre)));
    STEPS.forEach((q, i) => q.pts.forEach((_, j) => {
      const it = B.items[i][j], active = i === cur && j === k, done = i < cur || (i === cur && j < k); it.g.visible = done || i === cur && (active || !!q.pad || !!q.washer);
      it.mv.visible = done || active; if (it.nut) it.nut.visible = done || active;
      const o = active ? pose1(q, p) : {hw: 0, turn: 0, nut: 0}; it.mv.position.y = -o.hw; it.spin.rotation.y = -o.turn * Math.PI * 8; if (it.nut) it.nut.position.y = -o.nut * 26;
      if (q.kind === 'insert') it.mesh.material = active ? B.M.hot : B.M.brass;
      if (active) { if (G.parent !== it.g) it.g.add(G); B.M.hot.emissiveIntensity = (o.heat || 0) * .8; iron.visible = q.kind === 'insert'; driver.visible = !iron.visible; const tl = iron.visible ? iron : driver; tl.position.y = -o.hw - o.tool; driver.rotation.y = it.spin.rotation.y; tl.visible = t > .3 && p < 1; ring.position.y = -(q.kind === 'insert' ? 0 : q.pad ? 3 : 0) + .3; ring.visible = p < .98; ring.scale.setScalar(1 + .16 * Math.sin(performance.now() / 180)); }
    }));
    // turn the work so the tool points down where that is how it is done on the bench
    const d = toThree(s.dirs[k]); if (s.pose === 'down') goalQ.setFromUnitVectors(d, DOWN); else if (s.face) goalQ.setFromUnitVectors(d, new THREE.Vector3(...s.face)); else goalQ.identity();
    const jump = fresh ? 1 : 1 - Math.exp(-dt * 5); B.pivot.quaternion.slerp(goalQ, jump);
    if (!userView) { const c = s.cam2 && k > 1 ? s.cam2 : s.cam, goal = B.place(...c); if (fresh) B.cam.position.copy(goal); else { const r = B.cam.position.length() + (goal.length() - B.cam.position.length()) * jump; B.cam.position.lerp(goal, jump).setLength(r); } }
    B.ctl.target.set(0, 0, 0); B.ctl.update(); fresh = false;
    B.scene.updateMatrixWorld(); const W = $('v2').clientWidth, H = $('v2').clientHeight;
    [...$('pins').children].forEach((e, j) => { const it = B.items[cur][j]; it.g.localToWorld(tmp.set(0, 0, 0)); it.g.localToWorld(out.set(0, 1, 0)).sub(tmp); e.style.opacity = s.ghost || out.dot(aim.copy(B.cam.position).sub(tmp)) > 0 ? 1 : 0; tmp.project(B.cam); const x = (tmp.x + 1) / 2 * W + 20, y = (1 - tmp.y) / 2 * H + 16; e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; const fin = j < k || (j === k && p >= 1); e.className = 'pin ' + (fin ? 'done' : j === k ? 'on' : ''); });
  }
  const wires = window.startWiring && startWiring({SP, clamp, ease, esc, wake, world});
  let was = performance.now();
  (function run(now) {
    const dt = clamp((now - was) / 1000, 0, .1); was = now; tick(dt); const live = awake-- > 0;
    if (A.visible && live) { A.ctl.update(); A.renderer.render(A.scene, A.cam); }
    if (B.visible && (live || playing)) { guide(dt); B.renderer.render(B.scene, B.cam); }
    if (wires) wires(dt, live);
    requestAnimationFrame(run);
  })(was);
  document.documentElement.dataset.ready = '1';
}
start3D().catch(err => {
  console.error(err); document.documentElement.dataset.ready = 'failed';
  const m = $('v1').querySelector('.msg'); if (m) m.textContent = 'The 3D model could not load. The cross-sections and drawings below still show every joint.';
  const wires = window.startWiring && startWiring({SP, clamp, ease, esc, wake});
  let was = performance.now(); (function run(now) { const dt = clamp((now - was) / 1000, 0, .1); tick(dt); if (wires) wires(dt); was = now; requestAnimationFrame(run); })(was);
});
window.enclosure = {go, seek: (i, f) => { go(i, false); setPlay(false); t = dur(STEPS[i]) * f; frame2D(); wake(); }, count: STEPS.length};
}
