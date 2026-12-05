/* 💡 Estúdio de luz do editor (pacote de 28/11/2026, pedido do David: "um estúdio de luz e iluminação também";
   "poder selecionar só a janela de vidro do micro-ondas e aplicar uma luz ali, tela de TV, tela do computador, LED da impressora, máquina de venda").
   Cada objeto pode ter várias luzes. Cada luz tem:
   - a PARTE que acende (clicando nela na cena): só a face, a região parecida, toda a cor parecida, o objeto todo ou nenhuma;
   - o TIPO (tela, vidro, LED, fita, lâmpada ou livre), a COR e o BRILHO da parte;
   - a LUZ NO AMBIENTE (clareia e tinge o que está em volta): formato (ponto, para baixo, faixa), força, alcance e posição;
   - o EFEITO: fixa, pisca devagar, pisca rápido, respirando ou com mau contato.
   A prévia é a luz de verdade do desenho do jogo (shader do luz_motor.py). "🌙 Ver no escuro" escurece o escritório para conferir.
   Gravado em extras.pecas["andar|id"].luzes (💾 Salvar). No jogo, entra na próxima build. */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),3800);};
 const X=()=>window.hceExtras?.()||{pecas:{}};
 /* 30/11 (parte A do estudo de iluminação, como no V-Ray): cor pela temperatura em Kelvin e luminárias prontas com valores realistas.
    Ordem de montar: teto → mesas/abajures → telas e LEDs. Tela é fraca: brilha, mas quase não clareia em volta. */
 function kelvin(K){const t=K/100;let r,g,b;   /* temperatura de cor → RGB (aproximação usada em iluminação) */
  if(t<=66){r=255;g=99.4708025861*Math.log(t)-161.1195681661;b=t<=19?0:138.5177312231*Math.log(t-10)-305.0447927307;}
  else{r=329.698727446*Math.pow(t-60,-.1332047592);g=288.1221695283*Math.pow(t-60,-.0755148492);b=255;}
  const h=x=>Math.round(Math.min(255,Math.max(0,x))).toString(16).padStart(2,'0');return '#'+h(r)+h(g)+h(b);}
 const TEMPS=[[2700,'Abajur'],[3000,'Quente'],[4000,'Escritório'],[5000,'Dia'],[6500,'Tela']];
 const TIPOS={lampada:{t:'💡 Painel do teto',d:'luminária de escritório, 4.000 K',k:4000,brilho:1,modo:'regiao',amb:{on:true,forma:'baixo',forca:1,alcance:3.2,dist:.05}},
  spot:{t:'🔦 Spot embutido',d:'facho para baixo, 3.000 K',k:3000,brilho:1,modo:'regiao',amb:{on:true,forma:'baixo',forca:1.1,alcance:2.2,dist:.05}},
  abajur:{t:'🛋️ Abajur / de mesa',d:'luz quente e curta, 2.700 K',k:2700,brilho:.9,modo:'regiao',amb:{on:true,forma:'ponto',forca:.8,alcance:1.6,dist:.08}},
  arandela:{t:'🧱 Arandela',d:'na parede, 3.000 K',k:3000,brilho:.9,modo:'regiao',amb:{on:true,forma:'ponto',forca:.7,alcance:1.4,dist:.12}},
  tela:{t:'📺 Tela / TV / monitor',d:'brilha, mas clareia pouco, 7.000 K',k:7000,brilho:.6,modo:'regiao',amb:{on:true,forma:'ponto',forca:.25,alcance:.6,dist:.15}},
  vidro:{t:'🪟 Vidro aceso',d:'máquina de lanches, geladeira, 5.000 K',k:5000,brilho:.75,modo:'regiao',amb:{on:true,forma:'ponto',forca:.45,alcance:.9,dist:.12}},
  led:{t:'🔴 LED de aparelho',d:'impressora, roteador, botão',cor:'#ff3b30',brilho:1,modo:'face',amb:{on:true,forma:'ponto',forca:.35,alcance:.25,dist:.03}},
  fita:{t:'〰️ Fita de LED',d:'prateleira, balcão, 4.000 K',k:4000,brilho:1,modo:'regiao',amb:{on:true,forma:'faixa',forca:.7,alcance:1.2,dist:.05}},
  livre:{t:'✨ Livre',d:'tudo do seu jeito',k:4000,brilho:.8,modo:'regiao',amb:{on:true,forma:'ponto',forca:.8,alcance:2,dist:.1}}};
 for(const T of Object.values(TIPOS))if(T.k&&!T.cor)T.cor=kelvin(T.k);
 const CORES=[['#fff1c9','Branco quente'],['#eef6ff','Branco frio'],['#a9d4ff','Azul de tela'],['#ff3b30','Vermelho'],['#34c759','Verde'],['#ffb020','Âmbar'],['#b48cff','Roxo'],['#ff7ab8','Rosa'],['#3fd6d0','Ciano']];
 const MODOS=[['desenho','✏️ Desenhar forma'],['face','Só esta face'],['regiao','Região parecida'],['cor','Toda a cor parecida'],['tudo','Objeto inteiro'],['nenhuma','Nenhuma (só a luz)']];
 const PISCAS=[['fixa','Fixa'],['lento','Pisca devagar'],['rapido','Pisca rápido'],['respira','Respirando'],['falha','Mau contato']];
 const FORMAS=[['ponto','● Ponto'],['baixo','▼ Para baixo'],['faixa','▬ Faixa']];
 /* [v11] formas de luz desenhadas na superfície do objeto (pedido do David, 28/11: "um quadrado ou um círculo com a luz dentro") */
 const DESENHOS=[['ret','▭ Retângulo'],['arred','▢ Arredondado'],['circ','⚪ Círculo'],['linha','━ Linha']];
 const DES_PADRAO={tipo:'ret',w:.12,h:.08,giro:0,afast:.003,du:0,dv:0};
 const norm=v=>{const l=Math.hypot(v[0],v[1],v[2])||1;return [v[0]/l,v[1]/l,v[2]/l];};
 const cruz=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 /* onde a forma fica: um triângulo do objeto + o ponto dentro dele (segue o objeto quando ele se mexe) */
 function formaGeo(k,L){const a=achar(k);if(!a)return null;const d=L.des;
  if(!d||d.t==null){const g=geo(malha(a),a.p.tris);return {sig:'des-sem',tris:[],...g};}
  const m=malha(a),t=a.p.tris[Math.min(d.t,a.p.tris.length-1)],b=t*18,B=d.b||[1/3,1/3,1/3];
  let c=[0,1,2].map(i=>m[b+i]*B[0]+m[b+6+i]*B[1]+m[b+12+i]*B[2]);let n=norm(normalTri(m,t));if(d.flip)n=n.map(x=>-x);
  if(d.caixa){n=endireita(n);const mx=maxNa(a,m,n),dc=c[0]*n[0]+c[1]*n[1]+c[2]*n[2];c=c.map((x,i)=>x+n[i]*(mx-dc));}   /* 30/11: forma na face de fora, endireitada */
  c=[c[0]+(d.mx||0),c[1]+(d.my||0),c[2]+(d.mz||0)];   /* 30/11: "Mover a forma (X · Y · Z)" */
  let u=Math.abs(n[1])<.9?norm(cruz([0,1,0],n)):norm(cruz(n,[0,0,1]));let v=cruz(n,u);
  const g=(d.giro||0)*Math.PI/180,cs=Math.cos(g),sn=Math.sin(g),u2=u.map((x,i)=>x*cs+v[i]*sn),v2=v.map((x,i)=>-u[i]*sn+x*cs);
  const C=c.map((x,i)=>x+u[i]*(d.du||0)+v[i]*(d.dv||0)+n[i]*(d.afast??.003)),R=Math.max(d.w,d.h)/2;
  return {sig:'des',tris:[],centro:C,normal:n,caixa:[C[0]-R,C[1]-R,C[2]-R,C[0]+R,C[1]+R,C[2]+R],area:d.w*d.h,frame:{C,u:u2,v:v2,u0:u,v0:v,n,P0:c},andar:a.andar};}
 /* normal "endireitada": em cima/embaixo, ou na horizontal em passos de 45° (frente, lado, diagonal) */
 function endireita(n){if(Math.abs(n[1])>.7)return [0,n[1]>0?1:-1,0];const f=Math.atan2(n[0],n[2]),q=Math.round(f/(Math.PI/4))*(Math.PI/4);return [Math.sin(q),0,Math.cos(q)];}
 /* até onde o objeto vai nessa direção (a face de fora), guardado até a peça mudar */
 const MAXC=new Map();
 function maxNa(a,m,n){const k=a.p.id+'|'+(a.p.gpuVersion||0)+'|'+n.map(x=>x.toFixed(3)).join(',');if(MAXC.has(k))return MAXC.get(k);
  let mx=-1e9;for(const t of a.p.tris){const o=t*18;for(let j=0;j<18;j+=6){if(!(m[o+j]||m[o+j+1]||m[o+j+2]))continue;const d=m[o+j]*n[0]+m[o+j+1]*n[1]+m[o+j+2]*n[2];if(d>mx)mx=d;}}
  if(MAXC.size>200)MAXC.clear();MAXC.set(k,mx);return mx;}
 /* ponteiro → ponto no plano da forma, em qualquer câmera (livre: raio em perspectiva; as outras: conta exata sem perspectiva) */
 function telaPlano(fr,r){const E=ed(),pt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],P=fr.P0,nP=fr.n;
  const ponto=q=>{const s=E.project({x:q[0],y:q[1],z:q[2]});return [s.x*r.width,s.y*r.height];},s0=ponto(P),su=ponto(P.map((x,i)=>x+fr.u0[i])),sv=ponto(P.map((x,i)=>x+fr.v0[i]));
  const a11=su[0]-s0[0],a21=su[1]-s0[1],a12=sv[0]-s0[0],a22=sv[1]-s0[1],det=a11*a22-a12*a21;
  return (cx,cy)=>{const c=E.hcCam?.()||{};
   if(c.on&&c.eye&&c.F){const px=(cx-r.left)/r.width*2-1,py=1-(cy-r.top)/r.height*2,T=Math.tan(70*Math.PI/360),asp=r.width/r.height;
    const F=c.F,lR=Math.hypot(F[2],F[0])||1,CR=[-F[2]/lR,0,F[0]/lR],CU=[CR[1]*F[2]-CR[2]*F[1],CR[2]*F[0]-CR[0]*F[2],CR[0]*F[1]-CR[1]*F[0]];
    const d=[0,1,2].map(i=>F[i]+CR[i]*px*asp*T+CU[i]*py*T),den=pt(d,nP);if(Math.abs(den)<1e-9)return null;const k=pt(P.map((x,i)=>x-c.eye[i]),nP)/den;if(k<=0)return null;
    const B=d.map((x,i)=>c.eye[i]+x*k);return [pt(B.map((x,i)=>x-P[i]),fr.u0),pt(B.map((x,i)=>x-P[i]),fr.v0)];}
   if(Math.abs(det)<1e-9)return null;const dx=cx-r.left-s0[0],dy=cy-r.top-s0[1];return [(dx*a22-dy*a12)/det,(a11*dy-a21*dx)/det];};}
 function contorno(d){const w=d.w/2,h=(d.tipo==='linha'?Math.min(d.h,.012):d.h)/2,P=[];
  if(d.tipo==='circ'){for(let i=0;i<40;i++){const a=i/40*Math.PI*2;P.push([Math.cos(a)*w,Math.sin(a)*h]);}}
  else if(d.tipo==='arred'){const r=Math.min(w,h)*.45;for(const [cx,cy,a0] of [[w-r,h-r,0],[-w+r,h-r,90],[-w+r,-h+r,180],[w-r,-h+r,270]])for(let i=0;i<=8;i++){const a=(a0+i*90/8)*Math.PI/180;P.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r]);}}
  else P.push([-w,-h],[w,-h],[w,h],[-w,h]);return P;}
 function malhaForma(fr,d,cor,em){const P=contorno(d),out=new Float32Array(P.length*18),pt=([x,y])=>[0,1,2].map(i=>fr.C[i]+fr.u[i]*x+fr.v[i]*y);let o=0;
  const put=q=>{out[o++]=q[0];out[o++]=q[1];out[o++]=q[2];out[o++]=cor[0]+em;out[o++]=cor[1]+em;out[o++]=cor[2]+em;};
  for(let i=0;i<P.length;i++){put(fr.C);put(pt(P[i]));put(pt(P[(i+1)%P.length]));}return out;}

 /* ---------- peças e malhas ---------- */
 function achar(k){const E=ed();if(!E)return null;const [fn,id]=k.split('|');const fl=E.floors||[];for(let i=0;i<fl.length;i++){if(fl[i].name!==fn)continue;const p=fl[i].pieces.find(q=>String(q.id)===id);return p&&!p.deleted?{p,F:fl[i],andar:i}:null;}return null;}
 const malha=(a)=>a.p.cloneMesh||a.F.scene;
 const chaveDe=p=>(ed().cF()?.name||'')+'|'+p.id;
 /* cores originais (antes do brilho) de cada peça acesa */
 const G=new Map();   // k -> {mesh, orig: Map(t -> Float32Array(9)), sig}
 function corTri(k,mesh,t){const g=G.get(k);const o=g&&g.mesh===mesh&&g.orig.get(t);if(o)return [(o[0]+o[3]+o[6])/3,(o[1]+o[4]+o[7])/3,(o[2]+o[5]+o[8])/3];const b=t*18;return [(mesh[b+3]+mesh[b+9]+mesh[b+15])/3,(mesh[b+4]+mesh[b+10]+mesh[b+16])/3,(mesh[b+5]+mesh[b+11]+mesh[b+17])/3];}
 const lum=c=>.3*c[0]+.59*c[1]+.11*c[2];
 function parecida(a,b,tol){const sa=a[0]+a[1]+a[2]+1e-4,sb=b[0]+b[1]+b[2]+1e-4,dc=Math.abs(a[0]/sa-b[0]/sb)+Math.abs(a[1]/sa-b[1]/sb)+Math.abs(a[2]/sa-b[2]/sb);
  const la=lum(a)+.02,lb=lum(b)+.02,r=la>lb?la/lb:lb/la;return dc<=.008+tol*.0009&&r<=1.025+tol*.007;}
 function normalTri(m,t){const b=t*18,ux=m[b+6]-m[b],uy=m[b+7]-m[b+1],uz=m[b+8]-m[b+2],vx=m[b+12]-m[b],vy=m[b+13]-m[b+1],vz=m[b+14]-m[b+2];return [uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx];}
 const PARTES=new Map();
 /* a parte que acende: lista de triângulos da malha + centro, normal e caixa */
 function parte(k,L){if(L.parte?.modo==='desenho')return formaGeo(k,L);const a=achar(k);if(!a)return null;const m=malha(a),pt=L.parte||{},modo=pt.modo||'regiao';
  const sig=[k,a.p.gpuVersion,m.length,modo,pt.t0,pt.tol??15].join('|');const c=PARTES.get(L.id);if(c&&c.sig===sig)return c;
  if(modo==='nenhuma'||pt.t0==null&&modo!=='tudo'){const r={sig,tris:[],...geo(m,a.p.tris)};PARTES.set(L.id,r);return r;}
  const all=a.p.tris,t0=all[Math.min(pt.t0??0,all.length-1)],tol=pt.tol??15;let tris;
  if(modo==='tudo')tris=all.slice();
  else if(modo==='cor'){const c0=corTri(k,m,t0);tris=all.filter(t=>parecida(c0,corTri(k,m,t),tol));}
  else{/* crescer pelos vizinhos que dividem um vértice */
   const q=v=>Math.round(v*1000),key=(b)=>q(m[b])+','+q(m[b+1])+','+q(m[b+2]),viz=new Map();
   for(const t of all)for(let j=0;j<3;j++){const kk=key(t*18+j*6);let s=viz.get(kk);if(!s)viz.set(kk,s=[]);s.push(t);}
   const c0=corTri(k,m,t0),n0=normalTri(m,t0),l0=Math.hypot(...n0)||1,vis=new Set([t0]),fila=[t0];
   while(fila.length&&vis.size<60000){const t=fila.pop();for(let j=0;j<3;j++)for(const u of viz.get(key(t*18+j*6))||[]){if(vis.has(u))continue;
    if(modo==='face'){const n=normalTri(m,u),l=Math.hypot(...n)||1;if((n[0]*n0[0]+n[1]*n0[1]+n[2]*n0[2])/(l*l0)<.985||!parecida(c0,corTri(k,m,u),Math.min(tol,25)))continue;}
    else if(!parecida(c0,corTri(k,m,u),tol))continue;vis.add(u);fila.push(u);}}
   tris=[...vis];}
  const r={sig,tris,...geo(m,tris.length?tris:all)};PARTES.set(L.id,r);return r;}
 function geo(m,tris){let ax=0,ay=0,az=0,A=0,nx=0,ny=0,nz=0;const bb=[1e9,1e9,1e9,-1e9,-1e9,-1e9];
  for(const t of tris){const b=t*18,n=normalTri(m,t),ar=Math.hypot(...n)/2+1e-9;nx+=n[0];ny+=n[1];nz+=n[2];
   for(let j=0;j<3;j++){const o=b+j*6;ax+=m[o]*ar/3;ay+=m[o+1]*ar/3;az+=m[o+2]*ar/3;for(let c=0;c<3;c++){bb[c]=Math.min(bb[c],m[o+c]);bb[c+3]=Math.max(bb[c+3],m[o+c]);}}A+=ar;}
  const ln=Math.hypot(nx,ny,nz);return {centro:A?[ax/A,ay/A,az/A]:[0,0,0],normal:ln>1e-6?[nx/ln,ny/ln,nz/ln]:[0,1,0],caixa:bb,area:A};}

 /* ---------- a cada instante: luzes no shader e partes acesas ---------- */
 const hex=h=>{const n=parseInt((h||'#ffffff').slice(1),16);return [(n>>16&255)/255,(n>>8&255)/255,(n&255)/255];};
 let destaque=null;   // {k, tris, ate} — pisca rosa a parte escolhida
 function migrar(){for(const e of Object.values(X().pecas||{})){if(e.luz&&!e.luzes){if(e.luz.on)e.luzes=[{id:novoId(),tipo:'livre',parte:{modo:'nenhuma'},cor:e.luz.cor||'#ffe7a8',brilho:0,pisca:'fixa',amb:{on:true,forma:'ponto',forca:(e.luz.forca??60)/60,alcance:e.luz.alcance??2.5,dist:0,dx:0,dy:e.luz.alt!=null?0:0,dz:0}}];delete e.luz;}}}
 const novoId=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
 function tique(){try{const E=ed();if(!E?.floors)return;migrar();const t=performance.now()/1000,P=globalThis.__hcPisca||(()=>1),luzes=[],querer=new Map(),formas=[];
  for(const [k,e] of Object.entries(X().pecas||{})){if(!e.luzes?.length)continue;const a=achar(k);if(!a)continue;
   for(const L of e.luzes){if(L.off)continue;const pt=parte(k,L);if(!pt)continue;const f=L.pisca&&L.pisca!=='fixa'?P(L.pisca,t,L.fase||(L.fase=Math.random()*9)):1,cor=hex(L.cor),A=L.amb||{};
    if(A.on){const d=A.dist??.1,base=[pt.centro[0]+pt.normal[0]*d+(A.dx||0),pt.centro[1]+pt.normal[1]*d+(A.dy||0),pt.centro[2]+pt.normal[2]*d+(A.dz||0)];
     if(A.forma==='faixa'){const bb=pt.caixa,lx=bb[3]-bb[0],lz=bb[5]-bb[2],eixo=lx>=lz?0:2,ext=Math.max(lx,lz);for(const s of [-.36,0,.36]){const p=base.slice();p[eixo]+=s*ext;luzes.push({x:p[0],y:p[1],z:p[2],r:(A.alcance??1.4)*.75,cor,forca:(A.forca??1)*.55*f,tipo:'ponto',andar:a.andar});}}
     else luzes.push({x:base[0],y:base[1],z:base[2],r:A.alcance??2,cor,forca:(A.forca??1)*f,tipo:A.forma==='baixo'?'baixo':'ponto',andar:a.andar});}
    const m=Math.round(Math.max(0,Math.min(1,(L.brilho??.8)*f))*20)/20;
    if(pt.frame){const d=L.des,c=cor.map(x=>x*(.25+.75*m)),em=m>=.15?2:0,F=pt.frame;formas.push({id:L.id,andar:pt.andar,mesh:malhaForma(F,d,c,em),sig:[F.C.map(x=>x.toFixed(4)),F.u.map(x=>x.toFixed(3)),d.tipo,d.w,d.h,m,L.cor].join('|')});}
    if(pt.tris.length&&m>0){let q=querer.get(k);if(!q)querer.set(k,q=[]);q.push({id:L.id+pt.sig,tris:pt.tris,cor,m});}}}
  if(destaque&&performance.now()<destaque.ate){let q=querer.get(destaque.k);if(!q)querer.set(destaque.k,q=[]);const on=Math.floor(performance.now()/220)%2===0;q.push({id:'destaque'+destaque.tris.length,tris:destaque.tris,cor:[1,.25,.75],m:on?1:.35});}else destaque=null;
  globalThis.__hcLuzes=luzes;globalThis.__hcFormas=formas;pintar(querer);}catch(e){console.warn('luz',e);}}
 function pintar(querer){const E=ed();
  for(const k of new Set([...G.keys(),...querer.keys()])){const a=achar(k),q=querer.get(k)||[],g=G.get(k);
   if(!a){G.delete(k);continue;}const m=malha(a),lista=Array.isArray(q)?q:[];
   const sig=m.length+'|'+lista.map(x=>x.id+':'+x.m+':'+x.cor.join()).join(';');if(g&&g.mesh===m&&g.sig===sig)continue;
   /* volta as cores originais */
   if(g&&g.mesh===m)for(const [t,o] of g.orig)for(let j=0;j<3;j++){const b=t*18+j*6;m[b+3]=o[j*3];m[b+4]=o[j*3+1];m[b+5]=o[j*3+2];}
   const ng={mesh:m,orig:new Map(),sig};
   const alvo=new Map();for(const x of lista)for(const t of x.tris)alvo.set(t,[x.cor,x.m]);
   for(const [t,[c,v]] of alvo){const o=new Float32Array(9);for(let j=0;j<3;j++){const b=t*18+j*6;for(let c2=0;c2<3;c2++){const w=m[b+3+c2];o[j*3+c2]=w>=1.5?w-2:w;}}ng.orig.set(t,o);
    for(let j=0;j<3;j++){const b=t*18+j*6,s=.82+.18*Math.min(1,lum([o[j*3],o[j*3+1],o[j*3+2]])/.9),em=v>=.15?2:0;   /* +2 = "acesa": o shader não escurece nem tinge */
     for(let c2=0;c2<3;c2++)m[b+3+c2]=o[j*3+c2]*(1-v)+Math.min(1,c[c2]*s)*v+em;}}
   if(alvo.size)G.set(k,ng);else G.delete(k);
   if(a.p.cloneMesh)a.p.gpuVersion=(a.p.gpuVersion||0)+1;else E.refreshGL?.(a.andar);}}
 setInterval(tique,90);
 /* antes de gravar o cenário ou duplicar, nada muda: as cores acesas só vivem na tela */

 /* ---------- escolher a parte com um clique na cena ---------- */
 let mirando=false;
 function cliqueNaCena(e){if(!mirando||!J)return;const cv=root()?.querySelector('canvas');if(!cv||e.target!==cv)return;e.preventDefault();e.stopPropagation();e.stopImmediatePropagation?.();
  const a=achar(J.k);if(!a)return;const E=ed(),r=cv.getBoundingClientRect(),px=(e.clientX-r.left)/r.width,py=(e.clientY-r.top)/r.height,m=malha(a),cam=E.hcCam?.()||{};
  const v=cam.R&&cam.U?[cam.R[1]*cam.U[2]-cam.R[2]*cam.U[1],cam.R[2]*cam.U[0]-cam.R[0]*cam.U[2],cam.R[0]*cam.U[1]-cam.R[1]*cam.U[0]]:[0,0,0];
  let melhor=null,mp=Infinity,bari=null;
  for(let i=0;i<a.p.tris.length;i++){const t=a.p.tris[i],b=t*18,s=[0,1,2].map(j=>E.project({x:m[b+j*6],y:m[b+j*6+1],z:m[b+j*6+2]}));
   const d=(s[1].x-s[0].x)*(s[2].y-s[0].y)-(s[2].x-s[0].x)*(s[1].y-s[0].y);if(Math.abs(d)<1e-12)continue;
   const l1=((s[1].x-px)*(s[2].y-py)-(s[2].x-px)*(s[1].y-py))/d,l2=((s[2].x-px)*(s[0].y-py)-(s[0].x-px)*(s[2].y-py))/d,l3=1-l1-l2;if(l1<0||l2<0||l3<0)continue;
   const cx=(m[b]+m[b+6]+m[b+12])/3,cy=(m[b+1]+m[b+7]+m[b+13])/3,cz=(m[b+2]+m[b+8]+m[b+14])/3;
   const prof=cam.on&&cam.eye&&cam.F?(cx-cam.eye[0])*cam.F[0]+(cy-cam.eye[1])*cam.F[1]+(cz-cam.eye[2])*cam.F[2]:-(cx*v[0]+cy*v[1]+cz*v[2]);
   if(prof<mp){mp=prof;melhor=i;bari=[l1,l2,l3];}}
  if(melhor==null){aviso('Clique em cima do objeto escolhido');return;}
  const L=luzAtual();if(!L)return;
  if(L.parte?.modo==='desenho'){const t=a.p.tris[melhor],n=normalTri(m,t);
   const olho=cam.on&&cam.eye&&cam.F?cam.F.map(x=>-x):v,flip=(n[0]*olho[0]+n[1]*olho[1]+n[2]*olho[2])<0;
   const antes={...DES_PADRAO,...(L.des||{})};L.des={...antes,t:melhor,b:bari,du:0,dv:0,giro:0,flip,caixa:true};
   /* 30/11: arrastar de um canto ao outro desenha o retângulo do tamanho exato (clique simples: como antes) */
   const fr=formaGeo(J.k,L)?.frame;if(fr){
    const noPlano=telaPlano(fr,r),x0=e.clientX,y0=e.clientY,q0=noPlano(x0,y0)||[0,0],arrasto={mexeu:false};
    L.des.du=q0[0];L.des.dv=q0[1];   /* a forma começa exatamente sob o ponteiro, na face de fora */
    const mov=ev=>{ev.preventDefault();ev.stopPropagation();ev.stopImmediatePropagation?.();if(Math.hypot(ev.clientX-x0,ev.clientY-y0)<6&&!arrasto.mexeu)return;arrasto.mexeu=true;
     const q=noPlano(ev.clientX,ev.clientY);if(!q)return;L.des.w=Math.max(.005,Math.abs(q[0]-q0[0]));L.des.h=Math.max(.005,Math.abs(q[1]-q0[1]));L.des.du=(q[0]+q0[0])/2;L.des.dv=(q[1]+q0[1])/2;L.des.tipo=L.des.tipo==='circ'?'ret':L.des.tipo;
     aviso('✏️ '+(L.des.w*100).toFixed(1)+' × '+(L.des.h*100).toFixed(1)+' cm · solte no canto oposto');};
    const fim=ev=>{ev.preventDefault();ev.stopPropagation();ev.stopImmediatePropagation?.();window.removeEventListener('pointermove',mov,true);window.removeEventListener('pointerup',fim,true);
     if(!arrasto.mexeu){L.des.w=antes.w;L.des.h=antes.h;L.des.giro=antes.giro||0;}
     mirar(false);desenhar();aviso(arrasto.mexeu?'✅ Forma desenhada: '+(L.des.w*100).toFixed(1)+' × '+(L.des.h*100).toFixed(1)+' cm. Ajuste fino em Largura, Altura e Mover.':'✅ Forma colocada. Dica: clique num canto e arraste até o canto oposto para desenhar do tamanho certo.');};
    window.addEventListener('pointermove',mov,true);window.addEventListener('pointerup',fim,true);return;}
   mirar(false);desenhar();aviso('✅ Forma colocada. Ajuste tamanho, giro e posição; para mover um pouco, use "Mover ↔ / ↕".');return;}
  L.parte={...(L.parte||{}),t0:melhor,modo:(L.parte?.modo&&L.parte.modo!=='nenhuma'&&L.parte.modo!=='tudo')?L.parte.modo:(TIPOS[L.tipo]?.modo||'regiao')};
  PARTES.delete(L.id);mirar(false);const pt=parte(J.k,L);destaque={k:J.k,tris:pt?.tris||[],ate:performance.now()+1300};desenhar();aviso('✅ Parte escolhida: '+(pt?.tris.length||0)+' pedaços. Ajuste em "Tamanho da região" se pegou demais ou de menos.');}
 /* 30/11: com o estúdio aberto, clicar NA forma desenhada e arrastar move a forma pela face (sem mexer no objeto nem na câmera) */
 function pegaForma(e){if(mirando||!J||e.button!==0)return;const cv=root()?.querySelector('canvas');if(!cv||e.target!==cv)return;
  const L=luzAtual();if(!L||L.parte?.modo!=='desenho'||L.des?.t==null)return;const g=formaGeo(J.k,L);const fr=g?.frame;if(!fr)return;
  const E=ed(),r=cv.getBoundingClientRect(),d=L.des,hw=d.w/2,hh=(d.tipo==='linha'?Math.max(d.h,.03):d.h)/2;
  const cant=[[-hw,-hh],[hw,-hh],[hw,hh],[-hw,hh]].map(([x,y])=>{const q=fr.C.map((c,i)=>c+fr.u[i]*x+fr.v[i]*y),s=E.project({x:q[0],y:q[1],z:q[2]});return [r.left+s.x*r.width,r.top+s.y*r.height];});
  let dentro=false;for(let i=0,j=3;i<4;j=i++){const [xi,yi]=cant[i],[xj,yj]=cant[j];if(((yi>e.clientY)!==(yj>e.clientY))&&(e.clientX<(xj-xi)*(e.clientY-yi)/(yj-yi)+xi))dentro=!dentro;}
  if(!dentro)return;e.preventDefault();e.stopPropagation();e.stopImmediatePropagation?.();
  const noPlano=telaPlano(fr,r),q0=noPlano(e.clientX,e.clientY);if(!q0)return;const du0=d.du||0,dv0=d.dv||0;
  const mov=ev=>{ev.preventDefault();ev.stopPropagation();ev.stopImmediatePropagation?.();const q=noPlano(ev.clientX,ev.clientY);if(!q)return;d.du=du0+q[0]-q0[0];d.dv=dv0+q[1]-q0[1];};
  const fim=ev=>{ev.preventDefault();ev.stopPropagation();ev.stopImmediatePropagation?.();window.removeEventListener('pointermove',mov,true);window.removeEventListener('pointerup',fim,true);desenhar();aviso('✋ Forma movida. Arraste de novo para ajustar.');};
  window.addEventListener('pointermove',mov,true);window.addEventListener('pointerup',fim,true);aviso('✋ Movendo a forma…');}
 window.addEventListener('pointerdown',pegaForma,true);
 window.addEventListener('pointerdown',cliqueNaCena,true);
 window.addEventListener('click',e=>{if(mirando&&e.target===root()?.querySelector('canvas')){e.stopPropagation();e.preventDefault();}},true);
 function mirar(v){mirando=v;document.body.classList.toggle('hce-mirando',v);const b=$('#hce-lz-mirar');if(b){b.classList.toggle('at',v);b.textContent=v?'🎯 Clique na parte do objeto… (Esc cancela)':'🎯 Escolher a parte no objeto';}}

 /* ---------- 💡 painel do estúdio ---------- */
 let J=null;   // {k, idx}
 const luzesDe=k=>{const e=X().pecas[k]=X().pecas[k]||{};return e.luzes=e.luzes||[];};
 const luzAtual=()=>J?luzesDe(J.k)[J.idx]:null;
 function abrir(p){const E=ed();p=p||E?.state?.sel;if(!p||p.deleted){aviso('Escolha um objeto no escritório primeiro');return;}
  J={k:chaveDe(p),idx:0,nome:p.name};if(!luzesDe(J.k).length)nova('livre',true);
  let el=$('#hce-lz');if(!el){el=document.createElement('div');el.className='hce hce-lz';el.id='hce-lz';document.body.append(el);
   el.addEventListener('click',clique);el.addEventListener('input',entrada);el.addEventListener('change',entrada);el.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Escape'){if(mirando)mirar(false);else fechar();}});}
  el.hidden=false;desenhar();}
 function fechar(){mirar(false);const el=$('#hce-lz');if(el)el.hidden=true;J=null;globalThis.__hcAmbiente=1;window.hceSalvarExtras?.();}
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&mirando){mirar(false);}});
 function nova(tipo,silencio){const T=TIPOS[tipo]||TIPOS.livre,L=luzesDe(J.k);L.push({id:novoId(),tipo,parte:{modo:T.modo,tol:15},cor:T.cor,...(T.k?{k:T.k}:{}),brilho:T.brilho,pisca:'fixa',amb:{...T.amb,dx:0,dy:0,dz:0}});J.idx=L.length-1;if(!silencio){desenhar();mirar(true);aviso('Clique na parte do objeto que vai acender');}}
 function desenhar(){const el=$('#hce-lz');if(!el||!J)return;const LS=luzesDe(J.k),L=LS[J.idx];
  if(!L){el.innerHTML=`<div class="hce-lz-cab"><b>💡 Estúdio de luz</b><span>${esc(J.nome)}</span><button data-l="fechar" class="hce-lz-x">✕</button></div><div class="hce-lz-vazio">Nenhuma luz neste objeto.<button class="hce-bt ouro" data-l="nova">＋ Nova luz</button></div>`;return;}
  const A=L.amb||(L.amb={}),pt=L.parte||(L.parte={modo:'regiao',tol:15}),info=parte(J.k,L);
  el.innerHTML=`<div class="hce-lz-cab"><b>💡 Estúdio de luz</b><span title="${esc(J.nome)}">${esc(J.nome)}</span><button data-l="fechar" class="hce-lz-x" title="Fechar">✕</button></div>
  <div class="hce-lz-abas">${LS.map((x,i)=>`<button data-l="aba" data-i="${i}" class="${i===J.idx?'at':''}"><i style="background:${esc(x.cor)}"></i>${esc((TIPOS[x.tipo]?.t||'Luz').replace(/^\S+\s/,''))} ${i+1}${x.off?' (desligada)':''}</button>`).join('')}<button data-l="nova" title="Nova luz neste objeto">＋</button></div>
  <details class="hce-lz-fino hce-lz-guia"><summary>📐 Como montar a luz do ambiente <small>(${(globalThis.__hcLuzes||[]).filter(l=>(l.andar??0)===(ed()?.floors?.indexOf?.(ed().cF())??0)).length} de 16 luzes com alcance neste andar)</small></summary>
   <ol class="hce-lz-sub" style="margin:4px 0 6px;padding-left:18px"><li><b>Teto primeiro:</b> painéis de 4.000 K, um a cada 3 a 4 m.</li><li><b>Depois as mesas:</b> abajur ou luminária de mesa, 2.700–3.000 K, alcance curto.</li><li><b>Por último, telas e LEDs:</b> brilham, mas clareiam pouco (a tela é fraca de verdade).</li><li>Confira no 🌙 <b>Ver no escuro</b> em uns 15%, como no fim do dia.</li></ol>
   <p class="hce-lz-sub" style="margin:0">Cada andar mostra até 16 luzes com alcance ao mesmo tempo. As partes que só acendem não contam.</p></details>
  <section><h4>1 · Tipo de luz</h4><div class="hce-lz-tipos">${Object.entries(TIPOS).map(([k,T])=>`<button data-l="tipo" data-v="${k}" class="${L.tipo===k?'at':''}"><b>${T.t}</b><small>${T.d}</small></button>`).join('')}</div></section>
  <section><h4>2 · Onde acende</h4><button class="hce-bt cinza hce-lz-mira" id="hce-lz-mirar" data-l="mirar">🎯 Escolher a parte no objeto</button>
   <div class="hce-lz-seg">${MODOS.map(([v,t])=>`<button data-l="modo" data-v="${v}" class="${(pt.modo||'regiao')===v?'at':''}">${t}</button>`).join('')}</div>
   ${pt.modo==='desenho'?painelDesenho(L):''}
   ${pt.modo!=='desenho'&&pt.modo!=='tudo'&&pt.modo!=='nenhuma'&&pt.modo!=='face'?`<label class="hce-lz-c"><span>Tamanho da região <small>(menos ↔ mais parecido)</small></span><div><input type="range" data-a="tol" min="0" max="100" step="1" value="${pt.tol??15}"><output>${pt.tol??15}</output></div></label>`:''}
   <p class="hce-lz-sub">${pt.modo==='desenho'?(L.des?.t==null?'⚠️ Clique em 🎯 e depois, no objeto, clique num canto e arraste até o canto oposto.':'A forma acende colada no objeto e acompanha quando ele se mexe.'):pt.modo==='nenhuma'?'Nenhuma parte acende: só a luz no ambiente.':pt.t0==null&&pt.modo!=='tudo'?'⚠️ Ainda sem parte: clique em 🎯 e depois no objeto.':`Acende ${info?.tris.length||0} pedaços do objeto. <a href="#" data-l="ver">Mostrar onde</a>`}</p></section>
  <section><h4>3 · Cor e brilho</h4><div class="hce-lz-cores">${CORES.map(([c,t])=>`<button data-l="cor" data-v="${c}" title="${t}" class="${L.cor===c?'at':''}" style="background:${c}"></button>`).join('')}<label class="hce-lz-pick" title="Outra cor"><input type="color" data-a="cor" value="${esc(L.cor)}">🎨</label></div>
   <label class="hce-lz-c"><span>Temperatura da luz <small>(Kelvin)</small></span><div><input type="range" data-a="kel" min="2000" max="8000" step="100" value="${L.k||4000}"><output>${L.k?L.k+' K':'cor livre'}</output></div></label>
   <div class="hce-lz-seg">${TEMPS.map(([k,t])=>`<button data-l="kel" data-v="${k}" class="${L.k===k?'at':''}" title="${k} K"><i style="display:inline-block;width:10px;height:10px;border-radius:50%;background:${kelvin(k)};margin-right:4px"></i>${t}</button>`).join('')}</div>
   <label class="hce-lz-c"><span>Brilho da parte</span><div><input type="range" data-a="brilho" min="0" max="1" step="0.05" value="${L.brilho??.8}"><output>${Math.round((L.brilho??.8)*100)}%</output></div></label></section>
  <section><h4>4 · Luz no ambiente <label class="hce-lz-sw"><input type="checkbox" data-a="ambon" ${A.on?'checked':''}> ${A.on?'ligada':'desligada'}</label></h4>
   ${A.on?`<div class="hce-lz-seg">${FORMAS.map(([v,t])=>`<button data-l="forma" data-v="${v}" class="${(A.forma||'ponto')===v?'at':''}">${t}</button>`).join('')}</div>
   ${num('forca','Força',A.forca??1,0,3,.05,'×')}${num('alcance','Alcance',A.alcance??2,.1,10,.1,'m')}${num('dist','Distância da peça',A.dist??.1,-.5,1.5,.01,'m')}
   ${pt.modo==='desenho'?'<p class="hce-lz-sub">O brilho acompanha a forma. Para mover, use "Mover a forma (X · Y · Z)" na parte 2 ou arraste a forma.</p>':`<details class="hce-lz-fino"><summary>Mover a luz (X · Y · Z)</summary>${num('dx','X',A.dx||0,-3,3,.05,'m')}${num('dy','Y (altura)',A.dy||0,-3,3,.05,'m')}${num('dz','Z',A.dz||0,-3,3,.05,'m')}</details>`}`:''}</section>
  <section><h4>5 · Efeito</h4><div class="hce-lz-seg">${PISCAS.map(([v,t])=>`<button data-l="pisca" data-v="${v}" class="${(L.pisca||'fixa')===v?'at':''}">${t}</button>`).join('')}</div></section>
  <div class="hce-lz-pe"><label class="hce-lz-esc">🌙 Ver no escuro<input type="range" data-a="escuro" min="0" max="0.75" step="0.05" value="${(1-(globalThis.__hcAmbiente??1)).toFixed(2)}"></label>
   <div class="hce-lz-bts"><button class="hce-bt cinza" data-l="liga">${L.off?'▶ Ligar':'⏸ Desligar'}</button><button class="hce-bt cinza" data-l="dup">⧉ Duplicar</button><button class="hce-bt verm" data-l="apagar">🗑 Apagar luz</button><button class="hce-bt ouro" data-l="fechar">✓ Pronto</button></div>
   <p class="hce-lz-sub">No editor a luz já aparece. No jogo, entra na próxima build. Clique em 💾 Salvar para guardar.</p></div>`;
  mirar(mirando);}
 function painelDesenho(L){const d=L.des||(L.des={...DES_PADRAO}),fs=X().formasLuz||[];J.fil=J.fil||{n:4,dir:'baixo',esp:.04};
  return `<div class="hce-lz-seg">${DESENHOS.map(([v,t])=>`<button data-l="dtipo" data-v="${v}" class="${d.tipo===v?'at':''}">${t}</button>`).join('')}</div>
   ${num('dw','Largura',d.w,.005,2,.005,'m')}${d.tipo==='linha'||d.tipo==='circ'?'':num('dh','Altura',d.h,.005,2,.005,'m')}${num('dgiro','Girar',d.giro||0,-180,180,1,'°')}
   <p class="hce-lz-sub" style="margin:6px 0 2px"><b>Mover a forma (X · Y · Z)</b> · o brilho em volta vai junto</p>
   ${num('fmx','X',d.mx||0,-1,1,.005,'m')}${num('fmy','Y (altura)',d.my||0,-1,1,.005,'m')}${num('fmz','Z',d.mz||0,-1,1,.005,'m')}<p class="hce-lz-sub" style="margin:2px 0 6px">✋ Ou clique na forma, no escritório, e arraste.</p>
   <details class="hce-lz-fino"><summary>Afastar da superfície</summary>${num('dafast','Afastar',d.afast??.003,0,.05,.001,'m')}<p class="hce-lz-sub">Se a forma piscar ou "sumir" dentro do objeto, afaste um pouco.</p></details>
   <details class="hce-lz-fino"><summary>🔁 Repetir em fileira</summary><div class="hce-lz-fil"><label>Quantas<input type="number" data-f="n" min="2" max="40" value="${J.fil.n}"></label>
    <label>Para<select data-f="dir">${[['baixo','↓ baixo'],['cima','↑ cima'],['dir','→ direita'],['esq','← esquerda']].map(([v,t])=>`<option value="${v}" ${J.fil.dir===v?'selected':''}>${t}</option>`).join('')}</select></label>
    <label>A cada (m)<input type="number" data-f="esp" min="0.005" max="2" step="0.005" value="${J.fil.esp}"></label></div><button class="hce-bt cinza" data-l="fileira">Criar a fileira</button></details>
   <details class="hce-lz-fino"><summary>⭐ Minhas formas de luz (${fs.length})</summary><div class="hce-lz-fil"><label style="flex:1">Nome<input type="text" id="hce-lz-fnome" maxlength="40" placeholder="ex.: LED verde do servidor"></label></div><button class="hce-bt cinza" data-l="fguardar">⭐ Guardar esta forma</button>
    <div class="hce-lz-flista">${fs.map((f,i)=>`<span><button data-l="fusar" data-i="${i}" title="Usar nesta luz"><i style="background:${esc(f.cor)}"></i>${esc(f.nome)}</button><button data-l="fapagar" data-i="${i}" title="Tirar da lista">✕</button></span>`).join('')||'<small class="hce-lz-sub">Nenhuma ainda.</small>'}</div></details>`;}
 function num(k,t,v,mn,mx,st,u){return `<label class="hce-lz-c"><span>${t}</span><div><input type="range" data-a="${k}" min="${mn}" max="${mx}" step="${st}" value="${v}"><input type="number" data-a="${k}" min="${mn}" max="${mx}" step="${st}" value="${(+v).toFixed(2)}"><i>${u}</i></div></label>`;}
 function clique(e){const b=e.target.closest('[data-l]');if(!b||!J)return;e.preventDefault();const k=b.dataset.l,L=luzAtual(),LS=luzesDe(J.k);
  if(k==='fechar')return fechar();
  if(k==='nova')return nova('livre');
  if(k==='aba'){J.idx=+b.dataset.i;return desenhar();}
  if(!L)return;
  if(k==='tipo'){const T=TIPOS[b.dataset.v];L.tipo=b.dataset.v;L.cor=T.cor;if(T.k)L.k=T.k;else delete L.k;L.brilho=T.brilho;L.amb={...T.amb,dx:L.amb?.dx||0,dy:L.amb?.dy||0,dz:L.amb?.dz||0};if(L.parte?.t0!=null||T.modo==='tudo')L.parte={...L.parte,modo:T.modo};PARTES.delete(L.id);}
  else if(k==='mirar')return mirar(!mirando);
  else if(k==='dtipo'){L.des=L.des||{...DES_PADRAO};L.des.tipo=b.dataset.v;if(b.dataset.v==='linha'&&L.des.w<.1)L.des.w=.2;if(b.dataset.v==='circ')L.des.h=L.des.w;}
  else if(k==='fileira'){const d=L.des;if(!d||d.t==null){aviso('Coloque a forma primeiro (🎯)');return;}const n=Math.max(2,Math.min(40,+J.fil.n||2)),e=+J.fil.esp||.04,[ku,kv]={baixo:[0,-1],cima:[0,1],dir:[1,0],esq:[-1,0]}[J.fil.dir]||[0,-1];
   for(let i=1;i<n;i++){const c=JSON.parse(JSON.stringify(L));c.id=novoId();c.des.du=(d.du||0)+ku*e*i;c.des.dv=(d.dv||0)+kv*e*i;LS.push(c);}aviso('🔁 Fileira criada: '+n+' formas. Cada uma vira uma aba (dá para ajustar uma por uma).');}
  else if(k==='fguardar'){const nome=($('#hce-lz-fnome')?.value||'').trim()||('Forma '+((X().formasLuz||[]).length+1));const d=L.des||DES_PADRAO;
   const x=X();x.formasLuz=x.formasLuz||[];x.formasLuz.push({nome,tipo:L.tipo,des:{tipo:d.tipo,w:d.w,h:d.h,giro:d.giro||0,afast:d.afast??.003},cor:L.cor,brilho:L.brilho,pisca:L.pisca,amb:L.amb?{...L.amb}:null});window.hceSalvarExtras?.();aviso('⭐ "'+nome+'" guardada em Minhas formas de luz.');}
  else if(k==='fusar'){const f=(X().formasLuz||[])[+b.dataset.i];if(!f)return;L.tipo=f.tipo||L.tipo;L.cor=f.cor;L.brilho=f.brilho;L.pisca=f.pisca;if(f.amb)L.amb={...f.amb};L.parte={...L.parte,modo:'desenho'};L.des={...(L.des||{}),...f.des};if(L.des.t==null){desenhar();mirar(true);aviso('Clique onde a forma "'+f.nome+'" vai ficar');return;}}
  else if(k==='fapagar'){const x=X();x.formasLuz?.splice(+b.dataset.i,1);window.hceSalvarExtras?.();}
  else if(k==='modo'){L.parte={...L.parte,modo:b.dataset.v};PARTES.delete(L.id);if(b.dataset.v==='desenho'){L.des=L.des||{...DES_PADRAO};if(L.des.t==null){desenhar();mirar(true);aviso('Clique no lugar do objeto onde a forma vai ficar');return;}desenhar();return;}if(L.parte.t0==null&&!['tudo','nenhuma'].includes(b.dataset.v)){desenhar();mirar(true);aviso('Clique na parte do objeto');return;}const pt=parte(J.k,L);destaque={k:J.k,tris:pt?.tris||[],ate:performance.now()+1100};}
  else if(k==='ver'){const pt=parte(J.k,L);destaque={k:J.k,tris:pt?.tris||[],ate:performance.now()+1500};return;}
  else if(k==='cor'){L.cor=b.dataset.v;delete L.k;}
  else if(k==='kel'){L.k=+b.dataset.v;L.cor=kelvin(L.k);}
  else if(k==='forma')L.amb.forma=b.dataset.v;
  else if(k==='pisca')L.pisca=b.dataset.v;
  else if(k==='liga')L.off=!L.off;
  else if(k==='dup'){const c={...JSON.parse(JSON.stringify(L)),id:novoId()};if(c.des&&c.parte?.modo==='desenho')c.des.du=(c.des.du||0)+c.des.w*1.25;LS.push(c);J.idx=LS.length-1;}
  else if(k==='apagar'){LS.splice(J.idx,1);PARTES.delete(L.id);J.idx=Math.max(0,J.idx-1);if(!LS.length){const e2=X().pecas[J.k];delete e2.luzes;}}
  desenhar();}
 function entrada(e){const i=e.target;if(i.dataset?.f&&J){J.fil=J.fil||{};J.fil[i.dataset.f]=i.type==='number'?+i.value:i.value;return;}const k=i.dataset?.a;if(!k||!J)return;const L=luzAtual();if(!L)return;const v=i.type==='checkbox'?i.checked:i.type==='color'?i.value:+i.value;
  if(k==='escuro'){globalThis.__hcAmbiente=1-v;return;}
  if(k==='kel'){L.k=v;L.cor=kelvin(v);const o=i.closest('.hce-lz-c')?.querySelector('output');if(o)o.textContent=v+' K';const pk=$('#hce-lz input[type=color][data-a="cor"]');if(pk)pk.value=L.cor;return;}
  if(k==='cor'){L.cor=v;delete L.k;}else if(k==='brilho')L.brilho=v;else if(k==='tol'){L.parte.tol=v;PARTES.delete(L.id);}else if(k==='ambon'){L.amb.on=v;desenhar();return;}
  else if(/^fm(x|y|z)$/.test(k)){if(isFinite(v)){L.des=L.des||{...DES_PADRAO};L.des['m'+k.slice(2)]=v;}}
  else if(/^d(w|h|giro|du|dv|afast)$/.test(k)){if(isFinite(v)){L.des=L.des||{...DES_PADRAO};L.des[k.slice(1)]=v;if(L.des.tipo==='circ'&&k==='dw')L.des.h=v;}}
  else if(isFinite(v))L.amb[k]=v;
  /* espelha o outro campo (barra ↔ número) sem redesenhar tudo */
  const box=i.closest('.hce-lz-c');if(box){box.querySelectorAll(`[data-a="${k}"]`).forEach(o=>{if(o!==i)o.value=i.type==='range'&&o.type==='number'?(+v).toFixed(2):v;});const out=box.querySelector('output');if(out)out.textContent=k==='brilho'?Math.round(v*100)+'%':v;}
  if(k==='tol'&&e.type==='change'){const pt=parte(J.k,L);destaque={k:J.k,tris:pt?.tris||[],ate:performance.now()+900};desenhar();}
  if(k==='cor'&&e.type==='change')desenhar();}

 /* resumo para o cartão "💡 Luz do objeto" do painel da direita */
 function resumo(p){const e=X().pecas?.[chaveDe(p)],L=e?.luzes||[];if(!L.length)return '<p class="hce-sub" style="margin:0">Sem luz. Abra o estúdio para acender uma parte (tela, vidro, LED…) e iluminar em volta.</p>';
  return '<div class="hce-lz-res">'+L.map(x=>`<span><i style="background:${esc(x.cor)}"></i>${esc(TIPOS[x.tipo]?.t||'Luz')}${x.off?' · desligada':''}${x.pisca&&x.pisca!=='fixa'?' · '+esc(PISCAS.find(q=>q[0]===x.pisca)?.[1]||''):''}</span>`).join('')+'</div>';}
 window.hceLuz={abrir,fechar,resumo,estado:()=>({luzes:globalThis.__hcLuzes||[],acesas:[...G.keys()]}),forma:L=>J&&formaGeo(J.k,L)};
})();
