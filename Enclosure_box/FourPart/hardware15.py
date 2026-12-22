from pathlib import Path
import re

def install(s):
    """Keep the illustrated fastener guide embedded in the offline canvas."""
    fragment = Path(__file__).with_name('hardware15.html').read_text(encoding='utf-8-sig')
    panel, script = fragment.split('<!-- HW SCRIPT -->')
    for key in ('panel','script'):
        s = re.sub(f'<!-- hw-{key} -->.*?<!-- /hw-{key} -->','',s,flags=re.S)
    if "'Screws & inserts'" not in s:
        s=s.replace("'Assembly manual','Front & section'", "'Assembly manual','Screws & inserts','Front & section'")
        s=s.replace('<div id="info"></div>', '''<div id="info"></div><p><a href="#fasteners" onclick="all('nav button')[3].click()">View screw and insert locations →</a></p>''')
        s=s.replace('<div id="fast"></div>', '''<p><a href="#fasteners" onclick="all('nav button')[3].click()">Illustrated fastener guide →</a></p><div id="fast"></div>''')
        s=s.replace("['Aluminum flat bar','1'", "['M3 + nuts and washers','4','Feet · size to pad and floor thickness'],['Aluminum flat bar','1'")
        s=s.replace("['00 Chassis','1'", "['04 Legs','4','Ø16 × 5 · wide face down'],['00 Chassis','1'")
    anchor='</iframe></section>'
    assert anchor in s and "'Screws & inserts'" in s
    s=s.replace(anchor,anchor+'<!-- hw-panel -->'+panel+'<!-- /hw-panel -->',1)
    return s.replace('</html>','<!-- hw-script -->'+script+'<!-- /hw-script --></html>')

if __name__=='__main__':
    path=Path(__file__).resolve().parent.parent/'Peeling.html'
    path.write_text(install(path.read_text(encoding='utf8')),encoding='utf8')
