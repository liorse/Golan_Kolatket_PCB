from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
s=Path('solidcraft12.py').read_text()
s=s.replace("out=root/'Rev12'","out=root/'Rev14'").replace("('Base','00 Chassis','344450')","('Rev13/Base','00 Chassis','171719')").replace('Rev12/LabeledFront','Rev14/LabeledFront').replace('Peeling Rev 12','Peeling Rev 14').replace('Peeling-Rev12.step','Peeling-Rev14.step')
exec(s)
