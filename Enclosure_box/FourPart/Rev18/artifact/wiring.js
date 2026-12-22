/* Wiring animation. Box coordinates in mm, as in page.js.
   Board pins come from the KiCad files: main board x = 54 + bx, y = 153 - by; UI board x = 32 + bx, s = 105 - by.
   Wire routes, supply terminals, inlet tabs and switch tabs are drawn as a suggestion, not measured. */
window.startWiring = kit => {
const $ = id => document.getElementById(id), {SP, clamp, ease, esc, wake} = kit;
const seg = (p, a, b) => ease(clamp((p - a) / (b - a)));
const C = {red:'#d23b30', black:'#33393c', white:'#f1efe8', green:'#3f9b4b', blue:'#2f6fc4', yellow:'#e2b51f', orange:'#e07a22', violet:'#8a5cc0', grey:'#8b959a', brown:'#8a5a34'};
const P5 = 5.08, LIFT = 45;

/* ---- routes: o = how far the plug is pulled back, l = how far the hood is lifted ---- */
const rear = (xa, xb) => o => [[xa,196,28],[xa,190,29],[(xa+xb)/2,181,40],[xb,173+o,31],[xb,165+o,22]];
// The link plugs nearly touch the front of the supply, so both bundles pass to its left (x < 97).
const link = (xm, xu, xb, i) => (o, l) => { const p = SP(xu, 117 + o, 26), h = (2.5 - i) * 1.7;
  return [[xm,46-o,22],[xm,39-o*.6,22],[xm,43,33+l*.1],[xm+(xb-xm)*.5,62,42+l*.25],[xb,88,54+l*.5],[xb,103,74+l*.8],[xb,109.5,89+l],[xb+(xu-xb)*.2,110.5,96+h+l],[xb+(xu-xb)*.85,109.5,97+h+l],[p[0],p[1],p[2]+l]]; };
const side = (y, dz) => o => [[56.5+dz,199,28+dz],[54.5+dz,190,24+dz],[47,180,12+dz],[34,172,10+dz],[27,150,10+dz],[26,100,10+dz],[30,50,10+dz],[52,33,10+dz],[107,31,10+dz],[164,32,10+dz],[188,44,11+dz],[196,64,17+dz],[191+o*.7,y,22],[180+o,y,22]];

const STEPS = [
 {name:'Motor', title:'Motor terminal to J2', way:'Back plate to the rear edge of the main board', show:['chassis','feet','board','rear','term','ports'], c:[100,170,22], cam:[30,46,250],
  L:'Motor port', R:'Main board J2', plug:'J2', r:.95, spec:'4 wires, 18 to 22 AWG · 4-pole plug',
  wires:['MOT_A1','MOT_A2','MOT_B1','MOT_B2'].map((n, i) => ({a:String(i+1), b:`${i+1}  ${n}`, col:[C.black,C.green,C.red,C.blue][i], path:rear(100.44-P5*i, 105.81-P5*i)})),
  text:['Connect 1 to 1, 2 to 2, and so on. Read the numbers printed on both terminals.','Pins 1 and 2 are one motor coil. Pins 3 and 4 are the other. Keep each pair together.','Tug each wire, then push the plug into J2.'],
  stop:'Limits uses the same 4-pole plug. Label both plugs now, because swapping them would put motor drive on the limit inputs.'},
 {name:'Limits', title:'Limit switch terminal to J3', way:'Back plate to the rear edge of the main board', show:['chassis','feet','board','rear','term','ports'], c:[128,170,22], cam:[30,46,250],
  L:'Limits port', R:'Main board J3', plug:'J3', r:.85, spec:'4 wires, 22 AWG · 4-pole plug',
  wires:['LIM_X_IN','GND','LIM_Y_IN','GND'].map((n, i) => ({a:String(i+1), b:`${i+1}  ${n}`, col:[C.yellow,C.black,C.orange,C.grey][i], path:rear(148.08-P5*i, 130.25-P5*i)})),
  text:['Pins 1 and 2 go to the X switch, which is home.','Pins 3 and 4 go to the Y switch, which is the far end.','Label this plug LIMITS and push it into J3.'],
  stop:'Each switch has its own ground wire. Keep signal and ground paired all the way to the switch.'},
 {name:'Heater', title:'Heater terminal to J6', way:'Back plate to the rear edge of the main board', show:['chassis','feet','board','rear','term','ports'], c:[155,170,22], cam:[30,46,250],
  L:'Heater port', R:'Main board J6', plug:'J6', r:.95, spec:'2 wires, 18 AWG · 2-pole plug',
  wires:['+24V','HEATER_SW'].map((n, i) => ({a:String(i+1), b:`${i+1}  ${n}`, col:[C.red,C.violet][i], path:rear(185.56-P5*i, 147.05-P5*i)})),
  text:['Pin 1 carries +24 V to the heater.','Pin 2 is the switched return back to the board.','Label this 2-pole plug HEATER so it is not mistaken for the J1 supply plug.'],
  stop:'HEATER_SW is not ground. Never join it to the chassis, or the heater can stay on.'},
 {name:'Thermocouple', title:'Thermocouple to J7', way:'Through the gland, around the front, to the right side', show:['chassis','feet','board','rear','term','ports'], c:[112,110,15], cam:[-22,56,430],
  L:'PG7 gland', R:'Main board J7', plug:'J7', r:.85, spec:'Original thermocouple wire, uncut · 2-pole plug',
  wires:[{a:'TC +', b:'1  TC_P_IN', col:C.yellow, path:side(77.95, 1.1)}, {a:'TC −', b:'2  TC_N_IN', col:C.brown, path:side(83.03, -1.1)}],
  text:['Pull the cable in through the gland and leave some slack.','Run it low along the left wall, across the front, and up the right side. This keeps it away from the motor, heater and mains wires.','Fit the plug to J7, then tighten the gland on the outer jacket.'],
  stop:'Check the polarity for your thermocouple type. In the US color code, red is the negative wire. If it is reversed, the reading falls as the heater warms.'},
 {name:'USB', title:'USB adapter to J8', way:'Back plate to the left side of the main board', show:['chassis','feet','board','rear','term','ports'], c:[50,135,20], cam:[-42,46,290],
  L:'USB adapter', R:'Main board J8', plug:'J8', r:2, spec:'USB-A to Micro-B cable, 500 mm',
  wires:[{a:'USB-A', b:'Micro-B', col:C.black, path:o => [[26.5,176,28],[26,165,25],[18.5,146,17],[14,124,17],[17-o*.4,108,18],[28-o,106,17.5],[40-o,106,17.5]]}],
  text:['Fit the rear left leg screw first. The adapter covers it. Then plug the USB-A end into the back of the round adapter.','Run the cable low along the left wall to J8.','Coil the extra length in one wide loop against the left wall. It is not drawn here.'],
  stop:'The adapter may not work with every USB-C cable. Test that the board is detected with the cable plugged in both ways round.'},
 {name:'Mains', title:'IEC inlet to the power supply', way:'Rear left, above the bridge', mains:true, show:['chassis','feet','board','rear','term','ports','bar','psu'], ghost:['ports'], c:[78,166,66], cam:[-42,40,235],
  L:'IEC inlet', R:'Supply', r:1.45, spec:'3 wires, 16 AWG · insulated lugs',
  wires:[{a:'Earth', b:'3  Earth', col:C.green, path:() => [[58,171,76],[59,162.5,73],[70,160.5,66],[82,165,61],[94,170,60]]},
         {a:'N', b:'2  N', col:C.white, path:() => [[66,171,82],[67,163,80],[76,162,73],[85,163,69],[91.8,168.5,64.5],[93.4,174,61.5],[94,179.5,60]]},
         {a:'L', b:'1  L', col:C.black, path:() => [[74,171,82],[75.5,164,82],[82,161,79],[89.5,164.5,76],[93.4,170.5,71.5],[93.6,178,66.5],[94,185,63],[94,189,60]]}],
  text:['Unplug the cord. This step is for a qualified person.','Connect earth first, then N, then L. Follow the marks on the inlet, because its tabs are drawn only roughly here.','Check the narrow gap between the inlet and the supply, about 7 mm in the model. No wire or lug may be squeezed there.','Check with a meter how the two fuse holders are wired. Never put a fuse or switch in the earth wire.','Cover every tab and lug, and fit the guard over the supply terminals.'],
  stop:'Mains voltage can kill. Keep these three wires tied together and away from the 24 V wires. Check earth continuity before the first power-up.'},
 {name:'24 V', title:'Power supply to the switch and J1', way:'Red through the switch, black straight to the board', show:['chassis','feet','board','rear','term','ports','bar','psu'], ghost:['bar','ports'], c:[62,156,52], cam:[-44,38,330],
  L:'Supply', R:'Main board J1', plug:'J1', r:1.35, spec:'16 AWG red and black · 2-pole plug',
  wires:[{a:'5  +V', b:'', to:'Switch, terminal 1', part:0, via:true, row:0, col:C.red, path:() => [[94,151,60],[88,147,60],[76,138,60],[55,133,62],[38,140,68],[32,158,78],[31.5,177,82]]},
         {a:'', from:'Switch, terminal 2', b:'1  VIN_24V', part:1, row:0, col:C.red, path:o => [[21.5,177,76],[20,168,71],[23,167,58],[31,172,47],[50,175,40],[66,177+o*.3,35],[71.4,175+o*.7,29],[71.21,165+o,22]]},
         {a:'4  −V', b:'2  GND', row:1, col:C.black, path:o => [[94,160.5,60],[90,156,68],[87,144,73],[85,130,67],[82,122,50],[76,125,39],[69,142,37],[66.3,162+o*.4,37],[66,173+o,31],[66.13,165+o,22]]}],
  text:['Run red from +V along the front of the bridge to the switch, with the DC fuse chosen for your setup in line. Keep it away from the mains wires.','Run red from the other switch terminal to J1 pin 1, and black from −V to J1 pin 2.','Leave J1 unplugged. Have a qualified person measure 24 V and the polarity at the plug.','Unplug mains, wait for the supply to discharge, then plug in J1.'],
  stop:'Only the 24 V discrete board can take this plug. The older Main_Board takes 6–7 V and would be destroyed.'},
 {name:'Link A', title:'Display link: J4 to front J1', way:'Front edge of the main board to the top of the UI board', lift:true, show:['chassis','feet','board','rear','term','ports','bar','psu','hood','front','ui'], ghost:['hood','front','psu'], c:[107,82,70], cam:[-62,18,400],
  L:'Main board J4', R:'UI board J1', plug:'J4', plug2:'U1', r:.8, spec:'6 wires · 6-pole plug on each end',
  wires:['+3V3','GND','SPI_SCK','SPI_MOSI','TFT_CS','TFT_DC'].map((n, i) => ({a:`${n}  ${i+1}`, b:`${i+1}  ${n}`, col:[C.red,C.black,C.yellow,C.green,C.blue,C.orange][i], path:link(79.63+P5*i, 78.65+P5*i, 77+1.7*i, i)})),
  text:['Support the hood just above the chassis so it does not hang on the wires.','The link is straight through: pin 1 to pin 1, up to pin 6 to pin 6.','Label both plugs LINK A.'],
  stop:'Check with a meter that +3V3 and GND are not swapped or shorted before plugging in.'},
 {name:'Link B', title:'Button link: J5 to front J2', way:'Front edge of the main board to the top of the UI board', lift:true, show:['chassis','feet','board','rear','term','ports','bar','psu','hood','front','ui'], ghost:['hood','front','psu'], c:[107,82,70], cam:[-62,18,400],
  L:'Main board J5', R:'UI board J2', plug:'J5', plug2:'U2', r:.8, spec:'6 wires · 6-pole plug on each end',
  wires:['TFT_RST','TFT_BL','BTN_A','BTN_B','BTN_X','BTN_Y'].map((n, i) => ({a:`${n}  ${i+1}`, b:`${i+1}  ${n}`, col:[C.violet,C.white,C.yellow,C.green,C.blue,C.orange][i], path:link(113.73+P5*i, 114.65+P5*i, 87.3+1.7*i, i)})),
  text:['Link B sits to the right of link A, seen from the front.','Pin 1 goes to pin 1 again. Label both plugs LINK B.','Lead both links down on the left of the supply. The plugs sit very close to its front edge, so there is no room for wires between them.'],
  stop:'Links A and B use identical plugs. Swapping them puts 3.3 V on the display reset line and grounds the backlight.'},
 {name:'Close up', title:'Check everything, then lower the hood', way:'Hood straight down over the back plate', close:true, show:['chassis','feet','board','rear','term','ports','bar','psu','hood','front','ui'], ghost:['hood','front'], c:[107,107,60], cam:[-40,26,520],
  L:'', R:'', r:1, spec:'All nine connections', wires:[],
  text:['Tug every wire and check each label against the table below.','Tie the bundles away from the vents, the bridge edges and the screw holes.','Lower the hood slowly and watch the two links fold in.'],
  stop:'For the first power-up, leave the motor and heater plugs out at the back.'},
];

/* ---- pin-to-pin diagram ---- */
const PRE = s => s.close ? 1.5 : 1, EACH = s => s.wires.length > 4 ? 1.35 : s.wires.length < 2 ? 3.2 : 1.9, PLUG = s => s.close ? 3.5 : s.plug ? 1.8 : .4;
const dur = s => PRE(s) + EACH(s) * s.wires.length + PLUG(s) + 2.2;
let cur = 0, t = 0, playing = !matchMedia('(prefers-reduced-motion: reduce)').matches, loop = false, slow = false, seen = false, userView = false, fresh = true;
const X1 = 100, X2 = 188, rowY = r => 58 + r * 31;
function diagram(s) {
  const T = (x, y, t, a, extra = '') => `<text x="${x}" y="${y}" text-anchor="${a}" ${extra}>${esc(t)}</text>`;
  if (s.close) {
    const list = STEPS.filter(q => !q.close);
    return [list.length * 25 + 14, list.map((q, i) => `<g class="tick"><rect x="8" y="${10 + i * 25}" width="17" height="17" rx="3" fill="var(--sheet)" stroke="var(--ink-2)"/><path d="M12 ${19 + i * 25}l3.5 4 6-8" fill="none" stroke="var(--accent)" stroke-width="2.4"/></g>` + T(34, 23 + i * 25, `${q.name}: ${q.L} to ${q.R}`, 'start')).join('')];
  }
  const rows = Math.max(...s.wires.map((w, i) => (w.row ?? i))) + 1, H = 44 + rows * 31;
  let a = `<rect x="4" y="34" width="${X1 - 4}" height="${rows * 31 + 4}" rx="4" fill="var(--sheet)" stroke="var(--ink-2)"/><rect x="${X2}" y="34" width="${300 - X2 - 4}" height="${rows * 31 + 4}" rx="4" fill="var(--sheet)" stroke="var(--ink-2)"/>` + T(4, 23, s.L, 'start', 'font-weight="600"') + T(296, 23, s.R, 'end', 'font-weight="600"');
  s.wires.forEach((w, i) => {
    const y = rowY(w.row ?? i), x1 = w.part === 1 ? 172 : X1 - 8, x2 = w.part === 0 ? 128 : X2 + 8, len = x2 - x1;
    a += `<path d="M${x1} ${y}H${x2}" stroke="var(--rule)" stroke-width="2" stroke-dasharray="3 4"/><path class="w" d="M${x1} ${y}H${x2}" stroke="var(--ink-2)" stroke-width="7.4" stroke-dasharray="${len}" stroke-dashoffset="${len}" data-len="${len}"/><path class="w" d="M${x1} ${y}H${x2}" stroke="${w.col}" stroke-width="5.4" stroke-dasharray="${len}" stroke-dashoffset="${len}" data-len="${len}"/>`;
    if (w.col === C.green && w.a === 'Earth') a += `<path class="w" d="M${x1} ${y}H${x2}" stroke="${C.yellow}" stroke-width="1.8" stroke-dasharray="${len}" stroke-dashoffset="${len}" data-len="${len}"/>`;
    if (w.a) a += `<circle cx="${X1 - 8}" cy="${y}" r="4.6" fill="var(--steel)" stroke="var(--ink)"/>` + T(X1 - 18, y + 4.5, w.a, 'end', 'class="m"');
    if (w.b) a += `<circle cx="${X2 + 8}" cy="${y}" r="4.6" fill="var(--steel)" stroke="var(--ink)"/>` + T(X2 + 17, y + 4.5, w.b.replace('  ', ' '), 'start', 'class="m"');
    if (w.via) a += `<rect x="124" y="${y - 12}" width="52" height="24" rx="4" fill="var(--sheet)" stroke="var(--ink-2)"/>` + T(150, y + 4.5, 'Switch', 'middle');
  });
  return [H, a];
}
const btns = $('wMenu'); btns.innerHTML = STEPS.map((s, i) => `<button type="button" data-w="${i}" aria-pressed="false"><b>${i + 1}</b>${s.name}</button>`).join('');
const state = () => { const s = STEPS[cur], n = s.wires.length, u = (t - PRE(s)) / EACH(s), end = PRE(s) + n * EACH(s);
  return {s, k: clamp(Math.floor(u), 0, Math.max(0, n - 1)), grow: i => clamp((u - i) / .82), plug: ease(clamp((t - end) / (PLUG(s) * .8))), end}; };
function frame2D() {
  const q = state(), s = q.s; $('wScrub').value = Math.round(1000 * t / dur(s));
  const per = $('wSec').querySelectorAll('.w'); let n = 0;
  s.wires.forEach((w, i) => { const layers = w.col === C.green && w.a === 'Earth' ? 3 : 2; for (let k = 0; k < layers; k++) { const e = per[n++]; e.setAttribute('stroke-dashoffset', e.dataset.len * (1 - ease(q.grow(i)))); e.style.visibility = q.grow(i) > 0 ? 'visible' : 'hidden'; } });
  if (s.close) $('wSec').querySelectorAll('.tick path').forEach((e, i) => { e.style.visibility = t > .5 + i * .35 ? 'visible' : 'hidden'; });
}
function setPlay(v) { playing = v; $('wPlay').textContent = v ? 'Pause' : 'Play'; }
let on3D = () => {};
function go(i, start = true) {
  cur = (i + STEPS.length) % STEPS.length; t = 0; fresh = true; userView = false; const s = STEPS[cur];
  $('wTitle').textContent = s.title; $('wDir').textContent = s.way; $('wHw').textContent = s.spec; $('wDo').innerHTML = s.text.map(x => `<li>${esc(x)}</li>`).join(''); $('wStop').textContent = s.stop;
  btns.querySelectorAll('button').forEach((b, k) => b.setAttribute('aria-pressed', String(k === cur)));
  const [h, a] = diagram(s); $('wSec').setAttribute('viewBox', `0 0 300 ${h}`); $('wSec').innerHTML = a; $('wSec').setAttribute('aria-label', s.close ? 'Checklist of all connections' : `${s.L} to ${s.R}: ` + s.wires.map(w => `${w.a || w.from} to ${w.b || w.to}`).join('; '));
  if (start) setPlay(true); on3D(s); frame2D(); wake();
}
btns.onclick = e => { const b = e.target.closest('[data-w]'); if (b) go(+b.dataset.w); };
$('wPrev').onclick = () => go(cur - 1); $('wNext').onclick = () => go(cur + 1);
$('wPlay').onclick = () => { if (!playing && t >= dur(STEPS[cur]) - .05) t = 0; setPlay(!playing); };
$('wScrub').oninput = e => { setPlay(false); t = dur(STEPS[cur]) * e.target.value / 1000; frame2D(); };
$('wLoop').onclick = e => { loop = !loop; e.currentTarget.setAttribute('aria-pressed', loop); };
$('wSlow').onclick = e => { slow = !slow; e.currentTarget.setAttribute('aria-pressed', slow); };
$('wView').onclick = () => { userView = false; };
const eye = new IntersectionObserver(e => { seen = e[0].isIntersecting; }, {threshold: .25}); eye.observe($('v3'));
function tick(dt) {
  if (!playing || !seen) return; t += dt * (slow ? .5 : 1);
  if (t >= dur(STEPS[cur])) { if (loop) t = 0; else if (cur === STEPS.length - 1) { t = dur(STEPS[cur]); setPlay(false); } else return go(cur + 1); }
  frame2D();
}
window.wiring = {STEPS, LIFT, go, seek: (i, f) => { go(i, false); setPlay(false); t = dur(STEPS[i]) * f; frame2D(); wake(); }};

if (!kit.world) { go(0, playing); setPlay(playing); return tick; }

/* ---- 3D ---- */
const W = kit.world($('v3')), {root, parts, mat} = W, tubes = [];
const block = (parent, x0, x1, y0, y1, z0, z1, m) => { const b = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), m); b.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); parent.add(b); return b; };
const plugM = mat(0x55bd82), dark = mat(0x23292c), tab = mat(0xb9a36a, {metalness: .5, roughness: .4});
// back-plate terminals on the inside, inlet and switch tabs, supply terminal strip
for (const [c, n] of [[92.82,4],[140.46,4],[183.02,2]]) { block(parts.term, c - n * P5 / 2 - 1, c + n * P5 / 2 + 1, 203, 211, 22, 34, mat(0x3faa6b)); for (let i = 0; i < n; i++) block(parts.term, c + (i - (n - 1) / 2) * P5 - .5, c + (i - (n - 1) / 2) * P5 + .5, 195, 203, 26.5, 29.5, tab); }
for (const [x, z] of [[58,76],[66,82],[74,82]]) block(parts.rear, x - 2.4, x + 2.4, 169, 178, z - .6, z + .6, tab);
for (const [x, z] of [[31.5,82],[21.5,76]]) block(parts.rear, x - 2, x + 2, 177, 182, z - .6, z + .6, tab);
block(parts.psu, 92.5, 97, 145.5, 194, 55, 57.5, dark); for (const y of [189,179.5,170,160.5,151]) { const s = block(parts.psu, 92.6, 97, y - 3.4, y + 3.4, 57.5, 59, tab); s.name = 'terminal'; }
// plugs: seated box and the direction in which they are pulled off
const PL = {J1:[[62.1,75.3,153,165,17,28],[0,1,0]], J2:[[86.5,109.9,153,165,17,28],[0,1,0]], J3:[[110.9,134.3,153,165,17,28],[0,1,0]], J6:[[137.9,151.1,153,165,17,28],[0,1,0]], J4:[[75.6,109.1,46,58,17,28],[0,-1,0]], J5:[[109.7,143.2,46,58,17,28],[0,-1,0]], J7:[[167.7,180,73.9,87.1,17,28],[1,0,0]], J8:[[40,54,101.5,110.5,14.6,20.4],[-1,0,0]]};
const plugs = {};
for (const k in PL) { const g = new THREE.Group(); block(g, ...PL[k][0], k === 'J8' ? dark : plugM); root.add(g); plugs[k] = g; }
for (const [k, x0] of [['U1',74.6],['U2',110.6]]) { const g = new THREE.Group(), m = new THREE.Mesh(new THREE.BoxGeometry(33.5, 12, 11), plugM); m.position.set(...SP(x0 + 16.75, 111, 26)); m.rotation.x = Math.PI / 4; g.add(m); root.add(g); plugs[k] = g; }
STEPS.forEach((s, i) => s.wires.forEach((w, j) => { const m = mat(w.col, {roughness: .5}), mesh = new THREE.Mesh(new THREE.BufferGeometry(), m); mesh.frustumCulled = false; root.add(mesh); let stripe = null; if (w.a === 'Earth') { stripe = new THREE.Mesh(new THREE.BufferGeometry(), mat(C.yellow)); stripe.frustumCulled = false; root.add(stripe); } tubes.push({i, j, s, w, mesh, stripe, key: ''}); }));
const SEG = 90, RAD = 8;
class Shift extends THREE.Curve { constructor(c, r) { super(); this.c = c; this.r = r; } getPoint(u) { const p = this.c.getPointAt(clamp(u)); p.x += Math.sin(u * 60) * this.r; p.z += Math.cos(u * 60) * this.r; return p; } }
const curveOf = (w, o, l) => new THREE.CatmullRomCurve3(w.path(o, l).map(p => new THREE.Vector3(...p)), false, 'centripetal');
window.wiring.curve = (i, j, o = 0, l = 0) => curveOf(STEPS[i].wires[j], o, l).getSpacedPoints(160).map(p => p.toArray());
function shape(T, o, l) {
  const key = o.toFixed(2) + '|' + l.toFixed(2); if (key === T.key) return; T.key = key; T.curve = curveOf(T.w, o, l);
  T.mesh.geometry.dispose(); T.mesh.geometry = new THREE.TubeGeometry(T.curve, SEG, T.s.r, RAD);
  if (T.stripe) { T.stripe.geometry.dispose(); T.stripe.geometry = new THREE.TubeGeometry(new Shift(T.curve, T.s.r * .75), 200, .5, 5); }
}
const tip = new THREE.Mesh(new THREE.SphereGeometry(2.4, 20, 14), new THREE.MeshBasicMaterial({color: 0xe0561f})); root.add(tip);
W.ctl.addEventListener('start', () => { userView = true; });
on3D = s => { fresh = true; W.center(s.c); for (const k in parts) W.fade(k, !s.show.includes(k) ? 0 : (s.ghost || []).includes(k) ? .16 : 1); };
const tags = [$('wFrom'), $('wTo')], v = new THREE.Vector3();
function put(e, p, text) { e.textContent = text; v.set(...p); root.localToWorld(v); v.project(W.cam); const w = $('v3').clientWidth, h = $('v3').clientHeight, half = e.offsetWidth / 2 + 6, cap = $('wTitle').parentNode, top = cap.offsetTop + cap.offsetHeight + 20; e.style.transform = `translate(${clamp((v.x + 1) / 2 * w, half, w - half).toFixed(1)}px,${clamp((1 - v.y) / 2 * h - 24, top, h - 20).toFixed(1)}px) translate(-50%,-50%)`; }
go(0, playing); setPlay(playing);
return (dt, live) => {
  tick(dt); if (!W.visible || !(live || playing)) return;
  const q = state(), s = q.s, lift = s.lift ? LIFT : s.close ? LIFT * (1 - ease(clamp((t - 2.2) / 3))) : 0;
  for (const k of ['hood','front','ui']) parts[k].position.z = lift;
  const offOf = i => i < cur ? 0 : i > cur ? 14 : 14 * (1 - q.plug);
  STEPS.forEach((p, i) => { const o = offOf(i); if (p.plug) { const d = PL[p.plug][1]; plugs[p.plug].visible = i <= cur; plugs[p.plug].position.set(...d.map(x => x * o)); } if (p.plug2) { plugs[p.plug2].visible = i <= cur; const e = o * Math.SQRT1_2; plugs[p.plug2].position.set(0, e, e + lift); } });
  let tipOn = false;
  for (const T of tubes) {
    const g = T.i < cur ? 1 : T.i > cur ? 0 : ease(q.grow(T.j)); T.mesh.visible = g > 0; if (T.stripe) T.stripe.visible = g > 0; if (!g) continue;
    shape(T, offOf(T.i), T.s.lift ? lift : 0); T.mesh.geometry.setDrawRange(0, Math.ceil(g * SEG) * RAD * 6); if (T.stripe) T.stripe.geometry.setDrawRange(0, Math.ceil(g * 200) * 5 * 6);
    if (T.i === cur && T.j === q.k && g < 1) { tip.position.copy(T.curve.getPointAt(g)); tipOn = true; }
  }
  tip.visible = tipOn; W.root.updateMatrixWorld();
  if (!userView) { const goal = W.place(...s.cam); if (fresh) W.cam.position.copy(goal); else W.cam.position.lerp(goal, 1 - Math.exp(-dt * 5)); }
  fresh = false; W.ctl.target.set(0, 0, 0); W.ctl.update(); W.cam.updateMatrixWorld();
  const w = s.wires[q.k], showTags = !!w && t > .4 && t < q.end + .2; tags.forEach(e => { e.style.visibility = showTags ? 'visible' : 'hidden'; });
  if (showTags) { const pts = w.path(offOf(cur), s.lift ? lift : 0), clean = x => x.replace(/\s+/g, ' '); put(tags[0], pts[0], w.from || `${s.L} · ${clean(w.a)}`); put(tags[1], pts[pts.length - 1], w.to || `${s.R.replace('Main board ', '')} · ${clean(w.b)}`); }
  W.renderer.render(W.scene, W.cam);
};
};
