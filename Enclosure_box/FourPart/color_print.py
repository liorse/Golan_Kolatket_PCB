from pathlib import Path
import trimesh,numpy as np,zipfile
out=Path('Print')
def package(name,items):
 xml=['<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="Application">Peeling Rev 10</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources>']
 xml.append('<basematerials id="90">'+''.join(f'<base name="{label}" displaycolor="#{color}FF"/>' for file,label,color in items)+'</basematerials>')
 meta=['<?xml version="1.0" encoding="utf-8"?><config><object id="10"><metadata key="name" value="'+name+'"/><metadata key="extruder" value="1"/>']
 for i,(file,label,color) in enumerate(items,1):
  m=trimesh.load_mesh(out/(file+'.stl'))
  assert m.is_volume
  if i==1: x,y,_=m.extents
  xml.append(f'<object id="{i}" type="model" name="{label}" pid="90" pindex="{i-1}"><mesh><vertices>')
  xml.extend('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%tuple(v) for v in m.vertices)
  xml.append('</vertices><triangles>')
  xml.extend('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(v) for v in m.faces)
  xml.append('</triangles></mesh></object>')
  meta.append(f'<part id="{i}" subtype="normal_part"><metadata key="name" value="{label}"/><metadata key="extruder" value="{i}"/><mesh_stat face_count="{len(m.faces)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/></part>')
 xml.append('<object id="10" name="'+name+'" type="model"><components>'+''.join(f'<component objectid="{i}"/>' for i in range(1,len(items)+1))+f'</components></object></resources><build><item objectid="10" transform="1 0 0 0 1 0 0 0 1 {128-x/2} {128-y/2} 0"/></build></model>')
 meta.append('</object><plate><metadata key="plater_id" value="1"/><model_instance><metadata key="object_id" value="10"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="1"/></model_instance></plate></config>')
 with zipfile.ZipFile(out/(name+'.3mf'),'w',8,compresslevel=4) as z:
  z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="application/xml"/></Types>')
  z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  z.writestr('3D/3dmodel.model',''.join(xml))
  z.writestr('Metadata/model_settings.config',''.join(meta))
package('02-Back-plate',[('02-Back-plate','Back plate','C5DBDF'),('Rear-Inlay','Lettering','152F3A')])
package('03-Front-panel',[('03-Front-panel','Graphite','263B4F'),('Front-Ivory','Ivory','FFF1C7'),('Front-Amber','Amber','F4AB43'),('Front-Cyan','Cyan','65DFE6')])

