from pathlib import Path
import json
root=Path(__file__).resolve().parent
out=root/'Rev13'
src=(root/'rev12.py').read_text(encoding='utf-8-sig')
ns={'__file__':str(root/'rev12.py'),'__name__':'canvas13'}
exec(src.replace("(root.parent/'Peeling.html').write_text(s,encoding='utf8')","return s"),ns)
s=ns['canvas']()
a,b=s.split('const raw=')
r,c=b.split(',canvas=$')
rows=json.loads(r)
rows[0]=[rows[0][0],*json.loads((out/'base.json').read_text())]
s=a+'const raw='+json.dumps(rows,separators=(',',':'))+',canvas=$'+c
s=s.replace("'344450','ffffff'","'171719','ffffff'")
s=s.replace('Rev 12 · panel lettering','Rev 13 · self-supporting chassis rails').replace('Rev 12 panels · Rev 11 shell','Rev 13 base · Rev 12 panels · Rev 11 hood')
s=s.replace('FourPart/Rev12/Peeling-Rev12.sc','FourPart/Rev13/Peeling-Rev13.sc')
s=s.replace('<p><a href="FourPart/Rev12/02-Back-plate.3mf"', '''<p>Lower chassis · 45° rail supports · <a href="FourPart/Rev13/00-Chassis-H2D-Pro-Black.3mf" download>H2D Pro · black PETG HF</a> · <a href="FourPart/Rev13/00-Chassis-X1E-Black.3mf" download>X1E · black PLA Matte</a> · <a href="FourPart/Rev13/00-Chassis.stl" download>STL</a></p><p><a href="FourPart/Rev12/02-Back-plate.3mf"''')
(root.parent/'Peeling.html').write_text(s,encoding='utf8')
