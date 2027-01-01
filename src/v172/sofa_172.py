"""1.7.2 · sentar no sofá e tomar café (David, 01/01/2027: "a animação do Eduardo que vai até a sala do sr. Arnaldo, sentar e tomar café está errada").
1. O assento sai do próprio móvel: os sofás mudaram de lugar no editor e o assento antigo ficou para trás; os pontos novos nem tinham assento
   (a pessoa "sentava" no ar). Vale o sofá que está atrás de quem fica no ponto, de costas para ele. Sem sofá, o ponto é ignorado.
2. O gole repete (o movimento parava no último quadro depois de 6 s).
4. Xícara na mão.
3. Passagem suave entre sentar, beber e levantar."""
from hcmod import trocar

ASSENTO = r"""/* [1.7.2] assento do sofá: o móvel que está atrás do ponto */
function hcAssento(f,F){const a=(f.ang||0)*Math.PI/180,ux=Math.sin(a),uz=Math.cos(a),atras=(x,z)=>-(x-f.x)*ux-(z-f.z)*uz;
 const L=(F.pieces||[]).filter(p=>!p.deleted&&hceNomeBate(/Sofá|Sofa\b|Armchair|Poltrona/i,p)).map(p=>curBox(p)),em=(b,x,z,m)=>x>b[0]-m&&x<b[2]+m&&z>b[1]-m&&z<b[3]+m;
 if(f.seat&&atras(f.seat.x,f.seat.z)>.2&&L.some(b=>em(b,f.seat.x,f.seat.z,.1)))return f.seat;
 let r=null,m=1.3;for(const b of L){if(em(b,f.x,f.z,0))continue;const X=Math.abs(ux)>Math.abs(uz),cx=(b[0]+b[2])/2,cz=(b[1]+b[3])/2,lat=X?[b[1],b[3],f.z]:[b[0],b[2],f.x];
  if(lat[2]<lat[0]-.25||lat[2]>lat[1]+.25||atras(cx,cz)<=0)continue;const d=atras(cx,cz)-(X?b[2]-b[0]:b[3]-b[1])/2;if(d>=m)continue;
  const me=(lat[0]+lat[1])/2,q=lat[1]-lat[0]<.9?me:Math.max(lat[0]+.42,Math.min(lat[1]-.42,lat[2])),fr=(X?b[2]-b[0]:b[3]-b[1])/2-.24;m=d;r=X?{x:cx+Math.sign(ux)*fr,z:q,y:0}:{x:q,z:cz+Math.sign(uz)*fr,y:0};}   /* quadril a 24 cm da beirada: a canela fica para fora */
 return r;}
"""


def aplicar(h):
    h = trocar(h, "function vidaLugares(andar){", ASSENTO + "function vidaLugares(andar){", 'sofá: assento pelo móvel')
    h = trocar(h, "if(!q||!route(escada,q,'office'))continue;L.push({...f,x:q.x,z:q.z,ang:f.ang!==undefined?f.ang*Math.PI/180:null});",
               "if(!q||!route(escada,q,'office'))continue;const as=f.tipo==='sofa'?hcAssento(f,F):f.seat;if(f.tipo==='sofa'&&!as)continue;L.push({...f,x:q.x,z:q.z,ang:f.ang!==undefined?f.ang*Math.PI/180:null,...(as?{seat:as}:{})});", 'sofá: usa o assento')
    h = trocar(h, "const item=HC_CATALOG_BY_ID.get(pq.objeto);if(!item?.base)continue;const vp=n.vidaPose,cel=pq.clip==='celular_pe';",
               "if(pq.clip==='drink'&&HC_OBJ171.cafe&&n.vidaPose.hand){const H=n.vidaPose.hand,C=n.vidaPose.head||H,g=(pq.anchor.angle||0)/2,i=-.45*Math.max(0,Math.min(1,(.42-Math.hypot(H.x-C.x,H.y-C.y,H.z-C.z))/.2)),w=-i/.45,sx=Math.sin(i),cx=Math.cos(i),sy=Math.sin(g),cy=Math.cos(g);\n"
               "   hcObjMao('sofa-'+nome,{id:'cafe',escala:1,p:{x:H.x+Math.sin(g*2)*(.03+.03*w)+(C.x-H.x)*.45*w,y:H.y+.01+.1*w,z:H.z+Math.cos(g*2)*(.03+.03*w)+(C.z-H.z)*.45*w},q:[cy*sx,sy*cx,-sy*sx,cy*cx]});continue;}   /* [1.7.2] xícara na mão de quem está sentado */\n"
               "  const item=HC_CATALOG_BY_ID.get(pq.objeto);if(!item?.base)continue;const vp=n.vidaPose,cel=pq.clip==='celular_pe';", 'sofá: xícara na mão')
    return trocar(h, "else if(p.clip)pose(p.clip,{objeto:p.objeto!==undefined?(p.objeto||null):T.objeto});",
                  "else if(p.clip==='drink'&&p.lugar.seat){const ini=v.t<.6,w=Math.max(0,1-Math.min(v.t,p.dur-v.t)/.6);pose('drink',{objeto:p.objeto||T.objeto,time:v.clipT%6,...(w>0?{mistura:{clip:ini?'sofa_sit':'sofa_rise',time:ini?99:0,w}}:{})});}   /* [1.7.2] */\n"
                  "  else if(p.clip)pose(p.clip,{objeto:p.objeto!==undefined?(p.objeto||null):T.objeto});", 'sofá: gole repete')
