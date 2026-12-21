from pathlib import Path
s=Path('solidcraft12.py').read_text()
s=s.replace("out=root/'Rev12'","out=root/'Rev13'").replace("('Base','00 Chassis','344450')","('Rev13/Base','00 Chassis','171719')").replace('Peeling Rev 12','Peeling Rev 13').replace('Peeling-Rev12.step','Peeling-Rev13.step')
exec(s)
