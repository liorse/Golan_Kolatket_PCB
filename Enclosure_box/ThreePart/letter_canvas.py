from pathlib import Path
import numpy as np,trimesh,base64,json,re
p=Path("Peeling.html")
s=p.read_text(encoding="utf8")
a,b=s.split('const raw=')
raw,c=b.split(',canvas=$')
raw=json.loads(raw)
print([r[0] for r in raw])
def encode(arr):
    return base64.b64encode(arr.tobytes()).decode()
for j,path in enumerate(sorted(Path('ThreePart').glob('*.stl'))):
    m=trimesh.load_mesh(path)
    x,y,z=m.vertices.T
    v=[(x,y,z),(x,214-y,110-z),(x+3.3,211+z,106.7-y)][j]
    assert m.is_volume and len(x)<65536
    row=[['Chassis','Hood','Back plate'][j],encode(np.rint(np.column_stack(v)*100).astype('<i2')),encode(m.faces.astype('<u2'))]
    if j==2: raw[19]=row
    else: raw[j]=row
s=a+'const raw='+json.dumps(raw,separators=(',',':'))+',canvas=$'+c
def edit(x,y):
    global s
    assert x in s,x
    s=s.replace(x,y)
edit("T(108,16,'PEELING    /    2D',5)","T(108,30,'2D EXFOLIATOR',15)+T(108,108,'Designed by Lior Segev',7.2)+T(108,118,'Lab Automation Unit',6.5)")
edit("T(177,37,'IEC · 90°')","T(177,62,'IEC',6)")
edit("T(186,87,'USB',4)","T(186,68,'USB',5.8)")
edit("T(159,73,'TC')","T(159,68,'TC',5.8)")
edit("T(136,22,'24 V DC')+T(67,36,'PEELING   /   06',7)","T(136,21,'24 V DC',6)")
edit("T(a,73,t)","T(a,68,t,5.8)")
edit('uniform vec2 scale;', 'uniform vec2 scale;uniform float bodyId;')
edit('abs(dot(b,eye)),3.);}', 'abs(dot(b,eye)),3.);if((bodyId==1. && abs(p.z-p.y-24.29866)<.016 && p.x>45. && p.x<169.)||(bodyId==19. && abs(p.y-213.4)<.015))v=vec3(.065,.105,.135);}')
edit("vec('color',col);","vec('color',col);gl.uniform1f(un('bodyId'),i);")
edit("Math.PI,2.67][i]","Math.PI,2.67,0][i]")
edit(".04,.34][i]",".015,.34,Math.PI/4][i]")
edit("zoom=i===4?1.28","zoom=i===5?1.43:i===4?1.28")
edit("'Rear','Three prints'","'Rear','Three prints','Front'")
edit("window.onresize=()=>draw();view(4);","window.onresize=()=>draw();view(5);")
edit("In Three prints, drag Separate to the left to seat the plate. Select Assembly to see the electronics.","Select Front or Rear to inspect the 0.6 mm engraving. Dark shading highlights the recessed lettering. Select Three prints to see the sliding joints.")
edit("45° console · three prints","2D EXFOLIATOR")
edit("The orange back plate", "The orange back plate")
edit("Apply the four legends","The title and both credit lines are engraved. Apply the four key legends")
edit("Rev 06","Rev 07")
p.write_text(s,encoding='utf8')
