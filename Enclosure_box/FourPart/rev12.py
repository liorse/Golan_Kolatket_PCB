from pathlib import Path
import os,shutil,sys
root=Path(__file__).resolve().parent
os.chdir(root)
out=root/'Rev12'
out.mkdir(exist_ok=True)
def source(name):return (root/(name+'.py')).read_text(encoding='utf8')
def run(code,**kw):exec(code,{'__file__':str(root/'roof_canvas.py'),**kw})
def canvas():
 ns={'__file__':str(root/'roof_canvas.py')}
 exec(source('roof_canvas').split("(root.parent/'Peeling.html')")[0],ns)
 s=ns['s']
 def edit(a,b):
  nonlocal s
  assert a in s,a
  s=s.replace(a,b)
 edit('FourPart/Rev11/Peeling-Rev11.sc','FourPart/Rev12/Peeling-Rev12.sc')
 edit('Rev 11 · four-part enclosure','Rev 12 · panel lettering')
 edit('Rev 11 · print files','Rev 12 panels · Rev 11 shell')
 edit('FourPart/Rev11/02-','FourPart/Rev12/02-')
 edit('Full Rev 11 package','Original Rev 11 package')
 edit('Back plate · two-color 3MF','Back plate · black and white')
 edit('Engraved STL','Rear STL</a></p><p><a href="FourPart/Rev12/03-Front-panel.3mf" download>Front panel · black, white and orange</a> · <a href="FourPart/Rev12/03-Front-panel.stl" download>Front STL')
 edit('font-size:4.4px" text-anchor="middle"','font-size:5.2px;letter-spacing:.12px" text-anchor="middle"')
 edit('x="51" y="64">START/STOP','x="51" y="64.3" textLength="30" lengthAdjust="spacingAndGlyphs">START/STOP')
 edit('<text style="fill:#fff1c7" x="167" y="64">+ / CAL</text>', '<path fill="#fff1c7" d="M155.1 61.8h1.7v-1.7h1.2v1.7h1.7V63H158v1.7h-1.2V63h-1.7Z"/><text style="fill:#fff1c7" x="168.5" y="64.3">/ CAL</text>')
 edit('<text style="fill:#fff1c7;font-size:6px" x="167" y="95">−</text>','<path fill="#fff1c7" d="M164.7 92.6h4.6v1.2h-4.6Z"/>')
 edit('y="40" style="text-anchor:start;fill:#0e2028;font-size:4.4px" textLength="100" lengthAdjust="spacingAndGlyphs">Lab Automation Unit, Development Branch, PCF (2026)', 'y="41" style="text-anchor:start;fill:#ffffff;font-size:6px">Lab Automation Unit,<tspan x="13" dy="8">Development Branch, PCF (2026)</tspan>')
 for c in ['#0e2028','#142f36','#152f3a']:s=s.replace(c,'#ffffff')
 edit("'344450','80d9e2'","'344450','ffffff'")
 edit("'c5dbdf','263b4f'","'171719','171719'")
 edit("'#233649'","'#171719'")
 edit("207.4,98.7)","207.4,98.7,'#171719')")
 edit("207.4,4,'#f4b768'","207.4,4,'#29292b'")
 edit("207.4,4.3,'#f4b768'","207.4,4.3,'#29292b'")
 edit("rear+'<g", "rear.replace(/<text /g,'<text style=\"fill:white\" ')+'<g")
 edit("const inks=['#263b4f','#fff1c7','#f4ab43','#65dfe6']", "const inks=['#171719','#ffffff','#e56b20','#ffffff']")
 edit("custom[inks.indexOf(c)]","custom[['','#fff1c7','#f4ab43','#65dfe6'].indexOf(c)]")
 edit("'+frontArt+'</g>'","'+frontArt.replace(/#fff1c7|#65dfe6/g,'#ffffff').replaceAll('#f4ab43','#e56b20')+'</g>'")
 (root.parent/'Peeling.html').write_text(s,encoding='utf8')
if __name__=='__main__':
 mode=sys.argv[1]
 os.chdir(out)
 if mode=='canvas':canvas()
 elif mode=='rear':
  src=source('make_prints')
  run(src[:src.index('folder=')]+'def B(x,y,z,X,Y,Z):return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))\n'+"""
back=cq.Shape.importBrep('../Rear.brep')
folder=dest=Path('.')
"""+src[src.index('def write_stl'):src.index('for b,n in zip')]+src[src.index('def word'):].replace("word('Lab Automation Unit, Development Branch, PCF (2026)',4.0,201,72,True)","word('Lab Automation Unit,',6,201,71.5,True),word('Development Branch, PCF (2026)',6,201,63.5,True)"))
 elif mode=='front':
  run(source('extract_art').replace('../Peeling.html','../../Peeling.html'))
  run(source('front_print').replace("'Front.brep'","'../Front.brep'").replace("'Print/'","'./'"))

 elif mode=='package':
  import trimesh,zipfile,json
  def mesh(name):return trimesh.load_mesh(name+'.stl')
  trimesh.util.concatenate([mesh('Front-Ivory'),mesh('Front-Cyan')]).export('Front-White.stl')
  shutil.copyfile('Front-Amber.stl','Front-Orange.stl')
  ns={}
  exec(source('color_print').split("package('02-Back")[0].replace("Path('Print')","Path('.')").replace('Rev 10','Rev 12'),ns)
  for panel,inks,blank in [('02-Back-plate',[('Rear-Inlay','White','FFFFFF')],'Back'),('03-Front-panel',[('Front-White','White','FFFFFF'),('Front-Orange','Orange','E56B20')],'Front')]:
   items=[(panel,'Black','171719')]+inks
   ns['package'](panel,items)
   ref=mesh('../Rev11/'+blank+'-blank')
   assert abs(sum(mesh(i).volume for i,_,_ in items)-ref.volume)<1
   with zipfile.ZipFile(panel+'.3mf','a',8) as z:
    with zipfile.ZipFile(next((root/'Rev11').glob(panel+'-X1E*.3mf' if blank=='Front' else panel+'-X1E-Arachne.3mf'))) as old:
     cfg=json.loads(old.read('Metadata/project_settings.config'))
     cfg['filament_colour'][:len(items)]=['#'+c for _,_,c in items]
     z.writestr('Metadata/project_settings.config',json.dumps(cfg))
     print(panel,cfg['wall_generator'],z.testzip())
  for obj in mesh('Front-White').split():
   x,y,z=obj.centroid
   if 54<x<57 and 55<y<59:assert obj.euler_number==0


