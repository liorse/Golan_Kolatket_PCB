"""Dimension sheet in operator coordinates. Four SVG units per millimetre."""
from pathlib import Path
import numpy as np, trimesh
root=Path(__file__).resolve().parent
v=trimesh.load_mesh(root/'Rev16/Fit-check.stl').vertices
assert np.allclose(v.min(0),0) and np.allclose(v.max(0),[158,103,18.2])
def vertex(x,y,z):
 assert np.min(np.linalg.norm(v-[x,y,z],axis=1))<.005,(x,y,z)
for x in [21.5,136.5]:
 for y in [0,21,80,102]:vertex(x,y,0)
for x in [47.4,107.4]:
 for y in [28.5,73.5]:vertex(x,y,0)
for x in [44,115]:
 for y in [25,77]:vertex(x,y,.8)
for x in [8,150]:
 for y in [8,90]:
  for r,z in [(7,3),(4,18.2),(2.05,12.2),(2.05,18.2)]:vertex(x+r,y,z)
for x in [22.3,138.65]:
 for y in [36.275,67.225]:
  for z,w in [(0,18.4),(.6,17.2),(1.8,17.2)]:
   a=v[(abs(v[:,2]-z)<.001)&(abs(v[:,0]-x)<10)&(abs(v[:,1]-y)<10),:2]
   assert np.allclose(a.min(0),[x-w/2,y-w/2]) and np.allclose(a.max(0),[x+w/2,y+w/2])
a=['''<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 1188 840" role="img" aria-labelledby="title">
<title id="title">2D Exfoliator · Rev 16 fit-check prototype dimensions</title>
<defs><marker id="arr" viewBox="0 0 8 6" refX="8" refY="3" markerWidth="8" markerHeight="6" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M0 0L8 3L0 6Z" fill="#18676c"/></marker>
<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="#aac7c6"/></pattern></defs>
<style>text{font:14px 'Segoe UI',Arial,sans-serif;fill:#193742} .t{font-size:25px;font-weight:650}.h{font:bold 13px Consolas,monospace;letter-spacing:1.25px;fill:#17696d}.n{font:bold 15px Consolas,monospace;fill:#116369;paint-order:stroke;stroke:white;stroke-width:5px;stroke-linejoin:round}.m{font:14px Consolas,monospace}.s{font-size:13px;fill:#47626a}.b{font-weight:650} .dim{stroke:#18676c;marker-start:url(#arr);marker-end:url(#arr)}.ext{stroke:#83a8a8;stroke-width:.9}.hidden{stroke:#b3561e;stroke-dasharray:5 3;stroke-width:1.45;fill:none}.obj{stroke:#173744;stroke-width:1.6;fill:#e5efef}.cross{stroke:#55898b;stroke-dasharray:8 3 2 3;stroke-width:1}</style>
<rect width="1188" height="840" fill="white"/><rect x="22" y="22" width="1144" height="796" rx="3" fill="none" stroke="#aec7c7"/>
<path d="M22 87H1166M782 87V778M22 778H1166M782 350H1166M782 561H1166M22 674H782" stroke="#b0caca" fill="none"/>''']
def add(s):a.append(s)
def txt(x,y,t,c='',anchor='start',rot=0):
 add(f'<text x="{x}" y="{y}" class="{c}" text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{t}</text>')
def line(x,y,X,Y,c='ext'):add(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" class="{c}"/>')
def hd(x,X,y,o,p,t):
 line(x,o,x,y);line(X,p,X,y);line(x,y,X,y,'dim');txt((x+X)/2,y+5,t,'n','middle')
def vd(y,Y,x,o,p,t):
 line(o,y,x,y);line(p,Y,x,Y);line(x,y,x,Y,'dim');txt(x+5,(y+Y)/2,t,'n','middle',-90)
txt(44,45,'2D EXFOLIATOR   /   REV 16','h');txt(43,74,'Front panel fit check','t')
txt(1142,51,'MECHANICAL DRAWING    /    01','h','end');txt(1142,73,'All dimensions in mm   ·   A4 landscape   ·   Front view 1:1 at 100%','s','end')
txt(43,111,'01   OPERATOR VIEW','h')
add('<g transform="translate(88 176) scale(4)"><path d="M0 0H21.5V21H136.5V0H158V103H0Z M21.5 80H136.5V102H21.5Z M47.4 28.5H107.4V73.5H47.4Z" fill-rule="evenodd" fill="#e5efef" stroke="#173744" stroke-width=".42"/></g>')
for x in (120,688):
 for y in (208,536):
  for r in [28,16,8.2]:add(f'<circle cx="{x}" cy="{y}" r="{r}" class="hidden"/>')
  line(x-31,y,x+31,y,'cross');line(x,y-31,x,y+31,'cross')
for x in [177.2,642.6]:
 for y in [321.1,444.9]:
  for w,r,fill in [(73.6,2.7,'#bad5d4'),(68.8,2.2,'white')]:
   add(f'<rect x="{x-w/2}" y="{y-w/2}" width="{w}" height="{w}" rx="{r}" fill="{fill}" stroke="#173744" stroke-width="1.3"/>')
  line(x-13,y,x+13,y,'cross');line(x,y-13,x,y+13,'cross')
add('<rect x="264" y="276" width="284" height="208" class="hidden"/>')
hd(88,720,131,173,173,'158');hd(120,688,157,208,208,'142  POST PITCH')
vd(176,588,47,85,85,'103');vd(208,536,69,120,120,'82')
hd(174,634,231,182,182,'115');vd(176,260,601,630,630,'21')
hd(277.6,517.6,334,293,293,'60');vd(290,470,482,514,514,'45')
txt(381,383,'PIXEL WINDOW','h','middle');txt(381,405,'60 × 45','b','middle')
hd(177.2,642.6,625,480,480,'116.35  OPENING PITCH');vd(321.1,444.9,748,681,681,'30.95')
txt(399,550,'115 × 22 cutout','b','middle');txt(399,573,'1 mm link along bottom edge','s','middle')
txt(88,655,'Origin (0, 0) at upper left     ·     X increases right     ·     Y increases down','s')
add('<path d="M87 189V175H101" fill="none" stroke="#d36524" stroke-width="3"/>')
txt(804,115,'02   MEASUREMENT LOCATIONS','h')
for x,t in [(804,'Feature'),(980,'X'),(1092,'Y')]:txt(x,143,t,'b')
for i,(t,x,y) in enumerate([('Post centers','8 / 150','8 / 90'),('Upper openings','22.3/138.65','36.275'),('Lower openings','22.3/138.65','67.225'),('Window, top left','47.4','28.5'),('Pocket, top left','44','25'),('Glass, top left*','45','26')]):
 yy=167+i*26;line(804,yy-17,1144,yy-17);txt(804,yy,t);txt(980,yy,x,'m');txt(1092,yy,y,'m')
txt(804,329,'* Estimated glass position. Confirm on the PCB.','s')
txt(804,379,'03   DISPLAY FIT','h')
add('<rect x="807" y="402" width="142" height="104" class="hidden"/><rect x="809" y="404" width="138" height="100" class="obj"/><rect x="813.8" y="409" width="120" height="90" fill="white" stroke="#173744"/>')
txt(874,458,'60 × 45','b','middle')
for i,t in enumerate(['Pocket  71 × 52','Glass  69 × 50','Left  2.4     Right  6.6','Top / bottom  2.5','Window  2.1 left of center']):txt(964,411+23*i,t,'b' if i<2 else '')
txt(804,539,'3 mm plate   ·   2.2 deep pocket   ·   0.8 front lip','s')
txt(804,588,'04   POST SECTION   /   4 PLACES','h')
add('<path d="M850 741V717H866L890 661V595.4H905.6V643.4H938.4V595.4H954V661L978 717H994V741Z" fill="url(#hatch)" stroke="#173744" stroke-width="1.6"/>')
vd(595.4,741,830,887,848,'18.2');line(922,590,922,750,'cross')
for i,t in enumerate(['Ø8 post','Ø14 foot','Ø4.1 bore','6 deep','15.2 above back']):txt(1000,622+i*26,t,'b' if i==2 else '')
txt(922,763,'Front surface','s','middle')
txt(44,701,'05   CHERRY MX   /   4 PLACES','h')
txt(44,727,'18.4 × 18.4 at face    ·    17.2 × 17.2 minimum    ·    Narrow section 0.6 to 1.8 below face')
txt(44,752,'Check full key travel and all four pixel edges before printing the decorated panel.','s')
line(45,798,81,798,'hidden');txt(91,803,'Rear features','s');txt(305,803,'Detail views not to scale','s')
add('<path d="M805 793v10m0-5h200m0-5v10" stroke="#173744" stroke-width="1.7"/>')
txt(1017,803,'50 mm print check','s')
add('</svg>')
(root/'Rev16/Fit-check.svg').write_text('\n'.join(a),encoding='utf8')
