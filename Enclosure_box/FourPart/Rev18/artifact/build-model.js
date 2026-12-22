// Extract the Rev 18 meshes and panel artwork from Peeling.html for the published page.
// Run: node build-model.js   (writes model.json, one record per line, and art.json)
const fs=require('fs'),path=require('path');
const s=fs.readFileSync(path.join(__dirname,'../../../Peeling.html'),'utf8');
const rows=JSON.parse(s.split('const raw=')[1].split(',canvas=$')[0]);
const key=i=>i===0?'chassis':i===1?'hood':i===4?'board':i===5?'bar':i===6?'psu':i===20?'front':i===19?'rear':i>=23?'feet':
  [16,17,18].includes(i)?'term':i>=12&&i<=15?'ports':[2,3,7,8,9,10,11].includes(i)?'ui':null;
const out=rows.map((r,i)=>({key:key(i),name:r[0],v:r[1],f:r[2]})).filter(r=>r.key);
fs.writeFileSync(path.join(__dirname,'model.json'),'[\n'+out.map(r=>JSON.stringify(r)).join(',\n')+'\n]\n');
const front=s.match(/const frontArt=`([\s\S]*?)`;/)[1].replace(/#fff1c7|#65dfe6/g,'#ffffff').replaceAll('#f4ab43','#e56b20');
const rear=s.match(/const rearArt=`([\s\S]*?)`;/)[1];
const ports=[[148,56,'IEC'],[187.5,15,'24 V DC'],[187.5,62,'USB'],[157.5,62,'TC'],[121.18,62,'Motor'],[73.54,62,'Limits'],[30.98,62,'Heater']]
 .map(([x,y,t])=>`<text x="${x}" y="${y}" text-anchor="middle" dominant-baseline="central" font-family="Arial" font-weight="bold" font-size="5.8" fill="#ffffff">${t}</text>`).join('');
fs.writeFileSync(path.join(__dirname,'art.json'),JSON.stringify([{key:'front',svg:front},{key:'rear',svg:rear+ports}],null,1));
console.log(out.length,'meshes');
