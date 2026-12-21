import json
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'Rev10-source.html').read_text(encoding='utf8')
a,b=s.split('const raw=')
r,c=b.split(',canvas=$')
rows=json.loads(r)
rows[1]=['Hood · rounded roof',*json.loads((root/'Roof11.json').read_text())]
s=a+'const raw='+json.dumps(rows,separators=(',',':'))+',canvas=$'+c
def edit(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
edit('Rev 10 · four-part enclosure','Rev 11 · roof preview')
edit('Prototype · fit review','Canvas preview · Rev 10 print files')
edit("'587887','c6d9db'","'344450','80d9e2'")
edit('Side guides run along the incline.', 'The roof rolls into both sidewalls with a 9 mm radius. Each side has 14 vents with recessed returns across the roof. Side guides run along the incline.')
edit('The roof has no openings. Air enters through 15 low slots per side (3 × 12 each) and exits through 15 high right slots (3 × 25).','The Rev 11 preview pairs 14 high vents on each side with the existing low slots. The grooves turn over the 9 mm shoulders and stop 1.2 mm into the roof, leaving 1.8 mm of material on the flat top. The upper grooves are closed to the interior.')
edit('Choose Four parts to separate the shell, then Slide to inspect the front guides. Drag Separate to the left to seat the panel. Adjust the four filament colors below. The 3MF files use numbered filament slots. Assign your colors in the slicer.', 'Select Roof to see the curved shoulders and twin vent banks. Drag to orbit. The side vents continue as shallow grooves across the top. All downloads still use the Rev 10 hood.')
edit('1.02,0,.86][i]', '1.02,0,.86,.62][i]')
edit('.52,Math.PI/4,.35][i]', '.52,Math.PI/4,.35,.64][i]')
edit('zoom=i===5?', 'zoom=i===7?1.14:i===5?')
edit("'Front','Slide'","'Front','Slide','Roof'")
edit("$('#home').onclick=()=>view(4)","$('#home').onclick=()=>view(7)")
edit('window.onresize=()=>draw();view(5);','window.onresize=()=>draw();view(7);')
edit('gl_FragColor=vec4(mix(v,ink.rgb,ink.a),1.);','vec3 shade=v;if(bodyId==1. && pos.y>103.5 && pos.y<188.5 && pos.z>80.5){float d=min(pos.x,214.-pos.x);float groove=abs(mod(pos.y-105.+3.153846,6.307692)-3.153846);if(d<19.5 && groove<1.415){float inset=pos.z<101.?d:(d>9.?110.-pos.z:9.-length(vec2(9.-d,pos.z-101.)));shade*=1.-.54*smoothstep(.02,1.18,inset);}}gl_FragColor=vec4(mix(shade,ink.rgb,ink.a),1.);')
s=s.replace('Rev 11 · roof preview','Rev 11 · four-part enclosure').replace('Canvas preview · Rev 10 print files','Rev 11 · print files').replace('All downloads still use the Rev 10 hood.','The Rev 11 hood fits the Rev 10 plates and chassis.').replace('FourPart/Print/','FourPart/Rev11/').replace('Peeling-Rev10','Peeling-Rev11').replace('Full Rev 10 package','Full Rev 11 package').replace('Open the Rev 10 panel','Open the Rev 11 panel').replace('The Rev 11 preview pairs','The Rev 11 hood pairs').replace('<a href="FourPart/Peeling-Rev11.zip">','<a href="FourPart/Rev11/01-Hood.stl" download>Rounded hood STL</a> · <a href="FourPart/Peeling-Rev11.zip">')
(root.parent/'Peeling.html').write_text(s,encoding='utf8')

