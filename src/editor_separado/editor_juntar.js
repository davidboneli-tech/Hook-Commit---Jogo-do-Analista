/* ===== 🧩 Juntar em uma peça só (editor separado, 29/11/2026) =====
   O grupo selecionado (ou a seleção múltipla) vira UM objeto novo do catálogo:
   - as faces que ficam dentro de outra peça, ou encostadas nela, saem (teste por dentro da malha, com 3 raios);
   - o objeto novo entra no mesmo lugar, com o nome da maior peça (a aba Vida continua reconhecendo xerox, bebedouro…);
   - as peças de antes ficam excluídas (não apagadas): "↩ Desfazer junção" volta tudo de uma vez;
   - para não se perder ao reabrir, o objeto é guardado como um .glb no arquivo da página (igual aos .glb importados)
     e volta ao catálogo antes do cenário salvo abrir. */
(function(){
 const root=()=>document.getElementById('hc-integrated'),ed=()=>root()?.hcEdit;
 const aviso=(t,ms=4200)=>{const a=document.getElementById('hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),ms);};
 let ultima=null;

 function trisDe(F,p){const A=p.cloneMesh||F.scene,ts=p.cloneMesh?p.tris.map((_,i)=>i):p.tris,out=[];
  for(const t of ts){const o=t*18;if(o+17>=A.length)continue;let z=true;for(let k=0;k<18;k+=6)if(A[o+k]||A[o+k+1]||A[o+k+2])z=false;if(!z)out.push(A.subarray(o,o+18));}return out;}
 function caixa(T){const m=[1e9,1e9,1e9],M=[-1e9,-1e9,-1e9];for(const t of T)for(let k=0;k<18;k+=6)for(let j=0;j<3;j++){m[j]=Math.min(m[j],t[k+j]);M[j]=Math.max(M[j],t[k+j]);}return {m,M};}
 // raio a partir de p na direção do eixo ax (0,1,2): conta quantos triângulos de T ele cruza
 function cruza(T,p,ax){const a=(ax+1)%3,b=(ax+2)%3;let n=0;
  for(const t of T){const A=[t[a],t[b]],B=[t[6+a],t[6+b]],C=[t[12+a],t[12+b]],P=[p[a],p[b]];
   const d=(B[1]-C[1])*(A[0]-C[0])+(C[0]-B[0])*(A[1]-C[1]);if(Math.abs(d)<1e-12)continue;
   const u=((B[1]-C[1])*(P[0]-C[0])+(C[0]-B[0])*(P[1]-C[1]))/d,v=((C[1]-A[1])*(P[0]-C[0])+(A[0]-C[0])*(P[1]-C[1]))/d,w=1-u-v;
   if(u<0||v<0||w<0)continue;const h=u*t[ax]+v*t[6+ax]+w*t[12+ax];if(h>p[ax])n++;}return n;}
 const dentro=(T,bx,p)=>{for(let j=0;j<3;j++)if(p[j]<bx.m[j]-1e-4||p[j]>bx.M[j]+1e-4)return false;return cruza(T,p,0)%2===1&&cruza(T,p,1)%2===1&&cruza(T,p,2)%2===1;};
 function escondida(t,outras){const c=[0,1,2].map(j=>(t[j]+t[6+j]+t[12+j])/3);
  const u=[t[6]-t[0],t[7]-t[1],t[8]-t[2]],v=[t[12]-t[0],t[13]-t[1],t[14]-t[2]];let n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];const L=Math.hypot(...n);if(L<1e-12)return true;n=n.map(x=>x/L);
  const fora=[c[0]+n[0]*.002,c[1]+n[1]*.002,c[2]+n[2]*.002];
  for(const o of outras)if(dentro(o.T,o.bx,fora)||dentro(o.T,o.bx,c))return true;return false;}

 // .glb mínimo: uma malha com a cor em cada vértice (COLOR_0). [v20] Antes era uma parte por cor; com textura cada ponto tem uma cor.
 function fazGlb(base,nome){const nv=base.length/6,pos=new Float32Array(nv*3),col=new Float32Array(nv*3);let m=[1e9,1e9,1e9],M=[-1e9,-1e9,-1e9];
  for(let v=0;v<nv;v++)for(let j=0;j<3;j++){const x=base[v*6+j];pos[v*3+j]=x;m[j]=Math.min(m[j],x);M[j]=Math.max(M[j],x);col[v*3+j]=Math.pow(Math.min(1,Math.max(0,base[v*6+3+j])),2.2);}
  const off=pos.byteLength*2;
  const json={asset:{version:'2.0',generator:'Hook & Commit · juntar em uma peça só'},scene:0,scenes:[{nodes:[0]}],nodes:[{mesh:0,name:nome}],meshes:[{primitives:[{attributes:{POSITION:0,COLOR_0:1},material:0,mode:4}]}],
   materials:[{pbrMetallicRoughness:{baseColorFactor:[1,1,1,1],metallicFactor:0,roughnessFactor:1}}],
   accessors:[{bufferView:0,componentType:5126,count:nv,type:'VEC3',min:m,max:M},{bufferView:1,componentType:5126,count:nv,type:'VEC3'}],
   bufferViews:[{buffer:0,byteOffset:0,byteLength:pos.byteLength},{buffer:0,byteOffset:pos.byteLength,byteLength:col.byteLength}],buffers:[{byteLength:off}]};
  let js=new TextEncoder().encode(JSON.stringify(json));const jl=Math.ceil(js.length/4)*4,bl=Math.ceil(off/4)*4;
  const out=new Uint8Array(12+8+jl+8+bl),dv=new DataView(out.buffer);dv.setUint32(0,0x46546C67,true);dv.setUint32(4,2,true);dv.setUint32(8,out.length,true);
  dv.setUint32(12,jl,true);dv.setUint32(16,0x4E4F534A,true);out.fill(32,20,20+jl);out.set(js,20);
  dv.setUint32(20+jl,bl,true);dv.setUint32(24+jl,0x004E4942,true);out.set(new Uint8Array(pos.buffer),28+jl);out.set(new Uint8Array(col.buffer),28+jl+pos.byteLength);return out;}

 function selecionadas(){const E=ed();if(!E)return [];const F=E.cF(),s=E.state;let L=[...(s.multi||[])];if(s.sel)L.push(s.sel);L=[...new Set(L.flatMap(p=>E.assemblyMembers(p,F)))].filter(p=>p&&!p.deleted);return L;}
 function podeJuntar(){const L=selecionadas();if(L.length<2)return 'Selecione um grupo (ou várias peças com Shift) para juntar';
  if(L.some(p=>p.isWall||p.isDoor||p.exteriorWall))return 'Paredes e portas não entram na junção';
  if(L.some(p=>p.locked&&!p.catalogId&&!p.sourceId))return 'Mesas e sofás usados pelos personagens ficam separados';
  if(L.some(p=>p.userLocked))return 'Há peça bloqueada na seleção';return '';}

 async function juntar(){const E=ed();if(!E)return;const motivo=podeJuntar();if(motivo){aviso('🧩 '+motivo);return;}
  const F=E.cF(),L=selecionadas();aviso('🧩 Juntando '+L.length+' peças…',60000);await new Promise(r=>setTimeout(r,30));
  const P=L.map(p=>{const T=trisDe(F,p);return {p,T,bx:caixa(T)};});let total=0,tiradas=0;const tris=[];
  for(const a of P){const outras=P.filter(b=>b!==a&&b.T.length);for(const t of a.T){total++;
    const c0=[0,1,2].map(j=>(t[j]+t[6+j]+t[12+j])/3),perto=outras.filter(o=>c0.every((v,j)=>v>=o.bx.m[j]-.003&&v<=o.bx.M[j]+.003));
    if(perto.length&&escondida(t,perto)){tiradas++;continue;}tris.push(t);}}
  if(!tris.length){aviso('🧩 Não sobrou nenhuma face visível');return;}
  const bx=caixa(tris),cx=(bx.m[0]+bx.M[0])/2,cz=(bx.m[2]+bx.M[2])/2,y0=bx.m[1];
  const base=new Float32Array(tris.length*18);tris.forEach((t,i)=>{for(let k=0;k<18;k+=6){const o=i*18+k;base[o]=t[k]-cx;base[o+1]=t[k+1]-y0;base[o+2]=t[k+2]-cz;base[o+3]=t[k+3];base[o+4]=t[k+4];base[o+5]=t[k+5];}});
  const maior=P.slice().sort((a,b)=>(b.bx.M[0]-b.bx.m[0])*(b.bx.M[2]-b.bx.m[2])*(b.bx.M[1]-b.bx.m[1])-(a.bx.M[0]-a.bx.m[0])*(a.bx.M[2]-a.bx.m[2])*(a.bx.M[1]-a.bx.m[1]))[0].p;
  const stamp=Date.now().toString(36),arq='junta_'+stamp,item={id:'glb-'+arq,name:(maior.name||'objeto')+' (juntado)',sourceName:arq,pack:'Juntados',category:'📁 Importados',size:[bx.M[0]-bx.m[0],bx.M[1]-bx.m[1],bx.M[2]-bx.m[2]],base};
  const i=E.catalog.findIndex(c=>c.id===item.id);if(i>=0)E.catalog[i]=item;else E.catalog.push(item);
  const p=E.addCatalog(F,item.id);p.name=globalThis.hceNomeLivre?globalThis.hceNomeLivre(maior.name||'objeto'):item.name;
  p.dx=cx;p.dz=cz;p.dy=y0;
  for(const q of L){E.pushUndo(q);q.deleted=true;E.applyPiece(F,q);}
  E.state.undo.push({created:[p],floor:E.floors.indexOf(F)});
  E.state.multi.clear();E.state.sel=p;E.changed(p);
  ultima={p,L,F};botao();
  // guarda o .glb no arquivo da página (só no link do claude.ai); o 💾 Salvar leva a lista junto
  let guardou=false;try{const assets=window.claude?.use?await claude.use('assets'):null;
   if(assets){const f=window.hceGlbTexto(fazGlb(base,arq),arq+'.glb');const r=await assets.upload(f);const X=window.hceExtras?.();if(X){X.glb=(X.glb||[]).filter(g=>g.id!==item.id);X.glb.push({id:item.id,nome:arq+'.glb',url:r.url,b64:true,juntado:L.map(q=>q.id)});guardou=true;}}}catch(e){console.warn(e);}
  aviso('🧩 Pronto: '+L.length+' peças viraram uma só ('+(total-tiradas)+' faces; '+tiradas+' escondidas saíram). '+(guardou?'Clique em 💾 Salvar para guardar.':'Fora do claude.ai ela some ao fechar.')+' ↩ Desfazer junção volta tudo.',7000);}

 function desfazer(){const E=ed();if(!ultima||!E)return;const {p,L,F}=ultima;p.deleted=true;E.applyPiece(F,p);for(const q of L){q.deleted=false;E.applyPiece(F,q);}
  const X=window.hceExtras?.();if(X&&X.glb)X.glb=X.glb.filter(g=>g.id!==p.catalogId);E.state.sel=L[0];E.state.multi.clear();E.changed(L[0]);ultima=null;botao();aviso('↩ Junção desfeita: as peças voltaram.');}

 let caixaUi=null;
 function botao(){if(!caixaUi)return;const m=podeJuntar(),b=caixaUi.querySelector('[data-j="juntar"]'),d=caixaUi.querySelector('[data-j="desfazer"]');b.disabled=!!m;b.title=m||'Junta as peças selecionadas em um objeto só e tira as faces escondidas';d.style.display=ultima?'':'none';}
 function montar(){const g=root()?.querySelector('[data-ed="ungroup"]');if(!g){setTimeout(montar,800);return;}if(caixaUi&&document.contains(caixaUi))return;
  caixaUi=document.createElement('div');caixaUi.className='hce-juntar';
  caixaUi.innerHTML='<button type="button" data-j="juntar"><span>🧩 Juntar em uma peça só</span></button><button type="button" data-j="desfazer" style="display:none"><span>↩ Desfazer junção</span></button>';
  const linha=g.parentElement;linha.append(caixaUi);
  caixaUi.addEventListener('click',e=>{const j=e.target.closest('[data-j]')?.dataset.j;if(j==='juntar')juntar();else if(j==='desfazer')desfazer();});
  setInterval(()=>{if(caixaUi&&!document.contains(caixaUi)){caixaUi=null;montar();}else botao();},600);}
 const css=document.createElement('style');css.textContent='.hce-juntar{display:contents}';document.head.append(css);
 window.hceJuntar={juntar,desfazer,podeJuntar,selecionadas,fazGlb};
 montar();
})();
