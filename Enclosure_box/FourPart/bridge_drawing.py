"""Render a 1:1 A4 fabrication drawing from the project's ASCII bridge DXF."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import os
root=Path(__file__).resolve().parent
raw=(root.parent/'PSU-bridge.dxf').read_text().splitlines()
entities=[]
for k,v in zip(raw[::2],raw[1::2]):
    if k=='0': entities.append({'type':v})
    elif entities: entities[-1][k]=v
holes=sorted((float(e['10']),float(e['20']),2*float(e['40'])) for e in entities if e['type']=='CIRCLE')
assert holes==[(10,8.5,3.5),(10,31.5,3.5),(84.5,20,3.5),(139.5,20,3.5),(168,8.5,3.5),(168,31.5,3.5)]
assert {(float(e['10']),float(e['20'])) for e in entities if e['type']=='LINE'}=={(0,0),(175,0),(0,40),(175,40)}
for face,name in [('R','arial'),('B','arialbd')]:
    fm.registerFont(TTFont(face,str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/(name+'.ttf'))))
dest=root/'Rev16/PSU-bridge-fabrication.pdf'
c=canvas.Canvas(str(dest),pagesize=landscape(A4))
c.setTitle('Aluminum power supply bridge | Rev 16 fabrication drawing')
c.setAuthor('2D Exfoliator')
ink='#163440';teal='#006B66';grey='#48616C';pale='#D1DEDF';orange='#A34812'
def t(x,y,s,size=9,b=False,color=ink,a='left'):
    c.setFillColor(HexColor(color));c.setFont('B' if b else 'R',size)
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[a](x*mm,(210-y)*mm,s)
def l(x,y,X,Y,col=pale,w=.5):
    c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.line(x*mm,(210-y)*mm,X*mm,(210-Y)*mm)
def box(x,y,w,h,col,stroke=0):
    c.setLineWidth(.9);c.setStrokeColor(HexColor(ink));c.setFillColor(HexColor(col))
    c.rect(x*mm,(210-y-h)*mm,w*mm,h*mm,fill=1,stroke=stroke)
def dim(x,X,y,txt,bg='#FFFFFF'):
    l(x,y,X,y,teal)
    for u,v in [(x,1),(X,-1)]:
        for h in [-.8,.8]:l(u,y,u+2.3*v,y+h,teal)
    width=fm.stringWidth(txt,'B',9)/mm+3
    box((x+X-width)/2,y-2.5,width,5,bg)
    t((x+X)/2,y+1.1,txt,9,True,teal,'center')
def para(x,y,width,s,sz=9.2):
    lines=simpleSplit(s,'R',sz,width*mm)
    for j,line in enumerate(lines):t(x,y+j*4.3,line,sz)
    return y+len(lines)*4.3
t(12,13,'2D EXFOLIATOR     /     REV 16                                      FABRICATION     01 / 01',8.5,True,teal)
t(12,23,'Aluminum power supply bridge',21,True)
t(285,13,'QUANTITY   1     /     ALL DIMENSIONS IN mm',8.5,True,teal,'right')
t(285,22,'175 × 40 × 3 mm   •   6 × Ø3.5 through',13,True,ink,'right')
l(12,28,285,28,ink,1)
t(12,35,'01    TOP VIEW    /    FULL SIZE ON A4 LANDSCAPE',9,True,teal)
t(200,35,'FRONT EDGE BELOW',8,True,grey,'right')
for x in [23,198]:l(x,40,x,51,grey)
dim(23,198,43,'175')
stock='#F4F8F8'
box(23,52,175,40,stock,1)
# Ordinate dimensions share the front-left datum. Draw guides behind center marks.
def guide(x,y,X,Y):
    c.saveState()
    c.setDash(4,2)
    l(x,y,X,Y,grey,.4)
    c.restoreState()
t(21,49,'X 0',8.5,True,teal,'right')
for x in sorted({h[0] for h in holes}):
    X=23+x
    guide(X,50, X,92-min(h[1] for h in holes if h[0]==x))
    t(X,48.5,f'X {x:g}',8.5,True,teal,'center')
    for dx in (-.7,.7):l(X,50,X+dx,51.6,teal)
for y in sorted({h[1] for h in holes}):
    Y=92-y
    guide(23+min(h[0] for h in holes if h[1]==y),Y,200,Y)
    for dy in (-.7,.7):l(200,Y,198.4,Y+dy,teal)
    t(201,Y+1,f'Y {y:g}',8.5,True,teal)
l(198,92,200,92,teal)
t(201,93,'Y 0',8.5,True,teal)
for X in (33,191):l(X,86.5,X,90,grey,.4)
dim(33,191,88.7,'158',stock)
l(49,60.5,49,83.5,teal)
for Y,sign in [(60.5,1),(83.5,-1)]:
    for dx in (-.8,.8):l(49,Y,49+dx,Y+2.3*sign,teal)
box(45,69.5,8,5,stock)
t(49,73.1,'23',9,True,teal,'center')
for X in (107.5,162.5):l(X,75,X,81,grey,.4)
dim(107.5,162.5,79.5,'55',stock)
# Radius leader terminates on the circumference of C.
x,y,d=holes[2]
r=d/2
u,v=23+x-r/2**.5,92-y-r/2**.5
elbow=67
l(62,elbow,u-v+elbow,elbow,orange,.7)
l(u-v+elbow,elbow,u,v,orange,.7)
for dx,dy in [(2.3,1),(1,2.3)]:l(u,v,u-dx,v-dy,orange,.7)
t(62,elbow-1,f'6 × R{r:g}  (Ø{d:.2f} THRU)',9.5,True,orange)
l(15,52,22,52,grey);l(15,92,22,92,grey);l(16,52,16,92,teal)
for y,sgn in [(52,1),(92,-1)]:
    for dx in [-.8,.8]:l(16,y,16+dx,y+2.2*sgn,teal)
box(12,69,8,6,'#FFFFFF');t(16,73,'40',9,True,teal,'center')
for (x,y,d),ident in zip(holes,['A','B','C','D','E','F']):
    X=23+x;Y=92-y
    col=orange if ident in 'CD' else teal
    c.setLineWidth(.9);c.setStrokeColor(HexColor(col));c.setFillColor(HexColor('#FFFFFF'))
    c.circle(X*mm,(210-Y)*mm,d/2*mm,stroke=1,fill=1)
    l(X-3,Y,X+3,Y,ink,.35);l(X,Y-3,X,Y+3,ink,.35)
    label=X+(-6 if x==168 else 6)
    box(label-2.3,Y-2,4.6,4,stock)
    t(label,Y+1.1,ident,9,True,col,'center')
t(23,98,'(0, 0)   FRONT LEFT',8,True,teal)
t(110.5,98,'FRONT EDGE   /   X increases right, Y increases toward the rear',8,True,grey,'center')
t(198,98,'RIGHT',8,True,teal,'right')
t(12,107,'Orientation check',9,True,orange)
t(44,107,'A and B are 10 mm from the left end. E and F are 7 mm from the right end.',9.3)
t(211,35,'02    HOLE CENTERS',9,True,teal)
for x,v in [(211,'ID'),(235,'X'),(251,'Y'),(258,'Mount')]:t(x,43,v,8,True,grey,'right' if x in [235,251] else 'left')
for i,((x,y,d),key) in enumerate(zip(holes,'ABCDEF')):
    yy=51+7.4*i;l(211,yy-5,285,yy-5)
    t(211,yy,key,9,True,orange if key in 'CD' else teal)
    t(235,yy,f'{x:g}',9,False,ink,'right');t(251,yy,f'{y:g}',9,False,ink,'right')
    t(258,yy,'Supply' if key in 'CD' else 'Tower',9)
l(211,91,285,91)
t(211,98,'Center spacing',8.6,True,grey)
t(211,104,'Towers 158 × 23 mm   /   Supply 55 mm',8.6)
l(12,113,285,113,ink,.8)
steps=[
('01   Cut and square','Use flat 40 × 3 mm aluminum stock. Cut slightly long, then file the ends square to 175 mm. Check the width and thickness. Mark the front edge and left end.'),
('02   Mark and drill','Measure each center from the same front-left corner. Center-punch lightly. Wear eye protection and clamp the bar to a backing block. Drill six Ø3.5 mm holes square through.'),
('03   Deburr and inspect','Remove burrs from both faces and break sharp edges lightly. Leave the holes untapped and uncountersunk. Clean away chips. Check that the bar lies flat and M3 screws pass freely.'),
('04   Dry-fit the bridge','With power disconnected, place the bar across the four tall posts. Start all four screws by hand. Check the supply holes against C and D. Do not force the posts into alignment.'),
('05   Attach the supply','Lift the bar out. With the supply terminals to the left, fit two M3 × 6 pan screws with washers from below at C and D. Check thread engagement and the supply’s depth limit before tightening.'),
('06   Mount on the towers','Lower the assembly onto the towers. Fit four M3 × 8 button screws from above at A, B, E and F. Tighten evenly by hand. Check for rocking and clearance above the board and wires.')]
for i,(title,s) in enumerate(steps):
    x=12+93*(i%3);y=121+31*(i//3);t(x,y,title,10.6,True,teal)
    assert para(x,y+5.5,86,s,9.15)<y+30
l(12,182,285,182,ink,.8)
t(12,189,'PRINT CHECK',8.3,True,teal)
t(12,195,'Print at 100% / Actual size. Verify the line measures 50 mm before using the template.',9)
t(12,200,'If the scale differs, use the coordinates or PSU-bridge.dxf. The printed plastic bridge is a fit gauge only.',8.3,False,grey)
l(231,194,281,194,ink,1)
for x in [231,281]:l(x,192,x,196,ink,1)
t(256,190.5,'50 mm',9,True,ink,'center')
c.showPage();c.save()
