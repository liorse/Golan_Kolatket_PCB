from pathlib import Path
import zipfile,re,json,trimesh,os,xml.etree.ElementTree as ET
os.chdir(Path(__file__).resolve().parent)
out=Path('Rev14')
with zipfile.ZipFile('Rev13/00-Chassis-X1E-Black.3mf') as z:d={k:z.read(k) for k in z.namelist()}
with zipfile.ZipFile('Rev12/03-Front-panel.3mf') as z:cfg=json.loads(z.read('Metadata/project_settings.config'))
cfg['filament_colour'][:3]=['#171719','#FFFFFF','#E56B20']
cfg.update(enable_support='1',support_type='normal(auto)',support_style='grid',support_on_build_plate_only='1')
cfg['different_settings_to_system'][0]=';'.join(sorted(set(cfg['different_settings_to_system'][0].split(';')+['enable_support','support_type','support_style','support_on_build_plate_only'])))
d['Metadata/project_settings.config']=json.dumps(cfg).encode()
ns={'out':out}
src=Path('color_print.py').read_text().split("package('02-Back")[0].replace("out=Path('Print')","")
exec(src,ns)
items=[('03-Front-panel','Black','171719'),('Front-White','White','FFFFFF'),('Front-Orange','Orange','E56B20')]
ns['package']('03-Front-panel',items)
dest=out/'03-Front-panel.3mf'
with zipfile.ZipFile(dest) as z:
 d['Metadata/model_settings.config']=z.read('Metadata/model_settings.config').replace(b'03-Front-panel',b'03-Front-panel-Rev14')
 model=z.read('3D/3dmodel.model')
app=re.search(b'<metadata name="Application">.*?</metadata>',d['3D/3dmodel.model'])[0]
d['3D/3dmodel.model']=re.sub(b'<metadata name="Application">.*?</metadata>',app,model)
for k in ['3D/_rels/3dmodel.model.rels','3D/Objects/object_1.model']:del d[k]
with zipfile.ZipFile(dest,'w',8) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 assert len(ET.fromstring(z.read('3D/3dmodel.model')).findall('.//{*}mesh'))==3
print(cfg['printer_model'],cfg['filament_settings_id'][:3])
