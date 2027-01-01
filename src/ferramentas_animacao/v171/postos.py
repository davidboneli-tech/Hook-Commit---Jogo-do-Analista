import sys;sys.path.insert(0,'../p4');sys.argv=['x']
from jogo import *
abre('http://127.0.0.1:8890/index.html',json.load(open('../p4/save_inicio.json')));print(entra())
r=js("""(()=>{const o=document.getElementById('hc-integrated'),R={};for(const n of o.hcOffice.people()){const p=n.placement,a=p.angle||0,F=o.hcEdit.floors[n.floor||0],L=[];
 for(const q of F.pieces){if(q.deleted||q.isWall||!q.cloneMesh)continue;const m=q.cloneMesh;let b=[9,9,9,-9,-9,-9],k=0,tec=0;
  for(let i=0;i<m.length;i+=6){const dx=m[i]-p.x,dz=m[i+2]-p.z,x=dx*Math.cos(a)-dz*Math.sin(a),z=dx*Math.sin(a)+dz*Math.cos(a),y=m[i+1];if(Math.abs(x)>.45||z<-.7||z>1.0||y>1.3)continue;k++;b=[Math.min(b[0],x),Math.min(b[1],y),Math.min(b[2],z),Math.max(b[3],x),Math.max(b[4],y),Math.max(b[5],z)]}
  if(k>20)L.push([q.name,q.id,k,...b.map(v=>+v.toFixed(2))])}
 R[n.name]=[n.floor||0,p,L]}return JSON.stringify(R)})()""")
json.dump(r,open('postos.json','w',encoding='utf-8'),ensure_ascii=False)
for n,(f,p,l) in r.items():
  print(n,f,{k:round(v,2) for k,v in p.items() if isinstance(v,(int,float))});[print('    ',*x) for x in l]
