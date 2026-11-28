/* [1.4.0] Painel BI (destrava no pleno). Mesmos dados do Console SQL (banco hookcommit: vendas, clientes, produtos),
   somados aqui mesmo em JS. Filtros (mês, cidade, categoria), 4 indicadores e 4 gráficos em SVG; clicar numa barra filtra.
   Na 1ª vez: mini-tour da Renata (3 passos). No dia seguinte à promoção: aviso "Seu presente de pleno" no ícone. */
(()=>{
 const getL=(k,d)=>{try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v);}catch{return d;}};
 const setL=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));}catch{}};
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const camp=()=>{try{return window.parent.document.getElementById('hc-integrated')?.hcCampaign||null;}catch{return null;}};
 const nivel=()=>{try{return JSON.parse(localStorage.getItem('hc-player-profile-v1')||'{}').careerLevel||'junior';}catch{return 'junior';}};
 window.hcEhPleno=()=>['pleno','senior'].includes(nivel());
 const B=window.HC_BANCO;if(!B){console.warn('BI: banco ausente');return;}
 const reais=v=>'R$ '+v.toLocaleString('pt-BR',{minimumFractionDigits:0,maximumFractionDigits:0});
 const MESES={'08':'Agosto','09':'Setembro','10':'Outubro'};
 const prod=Object.fromEntries(B.produtos.linhas.map(p=>[p[0],{nome:p[1],cat:p[2]}]));
 const VENDAS=B.vendas.linhas.map(([id,data,cli,cidade,pid,q,valor])=>({id,data,mes:data.slice(5,7),cli,cidade,prod:prod[pid]?.nome||'?',cat:prod[pid]?.cat||'?',q,valor}));
 const F={mes:'',cidade:'',cat:''};
 const filtra=()=>VENDAS.filter(v=>(!F.mes||v.mes===F.mes)&&(!F.cidade||v.cidade===F.cidade)&&(!F.cat||v.cat===F.cat));
 const soma=(lista,chave)=>{const m=new Map();for(const v of lista)m.set(v[chave],(m.get(v[chave])||0)+v.valor);return [...m].sort((a,b)=>b[1]-a[1]);};
 const opcoes=(k,lista,rot)=>`<label class="hcb-f"><span>${rot}</span><select data-hcb="${k}"><option value="">Todos</option>${lista.map(([v,t])=>`<option value="${esc(v)}" ${F[k]===v?'selected':''}>${esc(t)}</option>`).join('')}</select></label>`;
 const CORES=['#4a8f8a','#336791','#c9a33d','#d1683d','#8a5fb0','#5f8460'];

 function barrasH(dados,filtro,cor){const max=Math.max(1,...dados.map(d=>d[1])),h=30,W=600;
  return `<svg viewBox="0 0 ${W} ${dados.length*h+4}" class="hcb-svg" role="img">${dados.map(([n,v],i)=>{const w=Math.max(2,(W-260)*v/max);
   return `<g class="hcb-bar" ${filtro?`data-hcb-set="${filtro}" data-v="${esc(n)}"`:''}><text x="0" y="${i*h+19}" class="hcb-l">${esc(n.length>18?n.slice(0,17)+'…':n)}</text><rect x="150" y="${i*h+5}" width="${w}" height="20" rx="5" fill="${cor}" ${filtro&&F[filtro]===n?'class="sel"':''}/><text x="${156+w}" y="${i*h+19}" class="hcb-v">${reais(v)}</text></g>`;}).join('')}</svg>`;}
 function colunas(dados){const max=Math.max(1,...dados.map(d=>d[1])),W=600,H=150,bw=W/dados.length;
  return `<svg viewBox="0 0 ${W} ${H+40}" class="hcb-svg" role="img">${dados.map(([m,v],i)=>{const h=Math.max(2,H*v/max),x=i*bw+bw*.2;
   return `<g class="hcb-bar" data-hcb-set="mes" data-v="${m}"><rect x="${x}" y="${H-h+10}" width="${bw*.6}" height="${h}" rx="6" fill="${F.mes===m?'#1f6f5c':'#4a8f8a'}"/><text x="${x+bw*.3}" y="${H-h+4}" text-anchor="middle" class="hcb-v">${reais(v)}</text><text x="${x+bw*.3}" y="${H+30}" text-anchor="middle" class="hcb-l">${MESES[m]||m}</text></g>`;}).join('')}</svg>`;}
 function rosca(dados){const tot=dados.reduce((s,d)=>s+d[1],0)||1;let a=-Math.PI/2;const R=78,r=46,c=95;
  const arcos=dados.map(([n,v],i)=>{const da=2*Math.PI*v/tot,a2=a+da,big=da>Math.PI?1:0,p=(ang,rad)=>[c+rad*Math.cos(ang),c+rad*Math.sin(ang)];
   const [x1,y1]=p(a,R),[x2,y2]=p(a2,R),[x3,y3]=p(a2,r),[x4,y4]=p(a,r);const d=dados.length===1?`M${c-R},${c}a${R},${R} 0 1,0 ${2*R},0a${R},${R} 0 1,0 ${-2*R},0M${c-r},${c}a${r},${r} 0 1,1 ${2*r},0a${r},${r} 0 1,1 ${-2*r},0`:`M${x1},${y1}A${R},${R} 0 ${big} 1 ${x2},${y2}L${x3},${y3}A${r},${r} 0 ${big} 0 ${x4},${y4}Z`;a=a2;
   return `<path class="hcb-bar${F.cat===n?' sel':''}" data-hcb-set="cat" data-v="${esc(n)}" d="${d}" fill="${CORES[i%CORES.length]}" fill-rule="evenodd"/>`;}).join('');
  return `<div class="hcb-rosca"><svg viewBox="0 0 190 190" class="hcb-svg" style="max-width:190px">${arcos}</svg><ul>${dados.map(([n,v],i)=>`<li class="hcb-bar" data-hcb-set="cat" data-v="${esc(n)}"><i style="background:${CORES[i%CORES.length]}"></i>${esc(n)}<b>${Math.round(100*v/tot)}%</b></li>`).join('')}</ul></div>`;}

 function renderBi(el){
  if(!window.hcEhPleno()){el.innerHTML='<div class="hcb"><div class="hcb-trava">🔒 O Painel BI abre quando você chegar a analista pleno.</div></div>';return;}
  const L=filtra(),tot=L.reduce((s,v)=>s+v.valor,0),cli=new Set(L.map(v=>v.cli)).size;
  const cidades=[...new Set(VENDAS.map(v=>v.cidade))].sort().map(c=>[c,c]),cats=[...new Set(VENDAS.map(v=>v.cat))].sort().map(c=>[c,c]);
  const meses=soma(L,'mes').sort((a,b)=>a[0].localeCompare(b[0]));
  const ativos=Object.entries(F).filter(([,v])=>v);
  el.innerHTML=`<div class="hcb">
   <header class="hcb-top"><div><h2>Painel de vendas</h2><small>Banco hookcommit · agosto a outubro de 2026 · os mesmos dados do Console SQL</small></div>
    <div class="hcb-filtros" data-hcb-area="filtros">${opcoes('mes',Object.entries(MESES),'Mês')}${opcoes('cidade',cidades,'Cidade')}${opcoes('cat',cats,'Categoria')}${ativos.length?'<button type="button" class="hcb-limpa" data-hcb-limpa>✕ Limpar filtros</button>':''}</div></header>
   <section class="hcb-kpis" data-hcb-area="kpis">
    <div><span>Faturamento</span><b>${reais(tot)}</b></div><div><span>Pedidos</span><b>${L.length}</b></div>
    <div><span>Ticket médio</span><b>${reais(L.length?tot/L.length:0)}</b></div><div><span>Clientes atendidos</span><b>${cli}</b></div></section>
   <section class="hcb-grade" data-hcb-area="graficos">
    <div class="hcb-card"><h3>Faturamento por mês</h3>${colunas(meses)}</div>
    <div class="hcb-card"><h3>Por categoria</h3>${rosca(soma(L,'cat'))}</div>
    <div class="hcb-card"><h3>Faturamento por cidade</h3>${barrasH(soma(L,'cidade'),'cidade','#336791')}</div>
    <div class="hcb-card"><h3>Top 5 produtos</h3>${barrasH(soma(L,'prod').slice(0,5),null,'#c9a33d')}</div></section>
   <p class="hcb-rod">💡 Clique numa barra, numa fatia ou num mês para filtrar o painel inteiro.</p></div>`;
  el.querySelectorAll('select[data-hcb]').forEach(s=>s.onchange=()=>{F[s.dataset.hcb]=s.value;renderBi(el);});
  el.querySelectorAll('[data-hcb-set]').forEach(g=>g.onclick=()=>{const k=g.dataset.hcbSet,v=g.dataset.v;F[k]=F[k]===v?'':v;renderBi(el);});
  el.querySelector('[data-hcb-limpa]')?.addEventListener('click',()=>{F.mes=F.cidade=F.cat='';renderBi(el);});
  if(!getL('hc-bi-tour-v1',false))setTimeout(()=>miniTour(el),500);
 }

 /* ---------- mini-tour da Renata (3 passos) ---------- */
 const foto=()=>{try{return camp()?.retrato?.('renata','sorrindo')||'';}catch{return '';}};
 const PASSOS=[['kpis','Em cima ficam os números que a diretoria olha primeiro: quanto entrou, quantos pedidos, o ticket médio e quantos clientes compraram.'],
  ['filtros','Aqui você filtra por mês, cidade e categoria. Tudo no painel muda junto. Bom para responder "e só em Campinas?" sem escrever uma consulta nova.'],
  ['graficos','E os gráficos também filtram: clique numa barra ou numa fatia. Quando chegarem pedidos de painel, é aqui que você prepara a entrega. Bom trabalho, analista pleno!']];
 function miniTour(el,i=0){document.getElementById('hcb-tour')?.remove();if(i>=PASSOS.length){setL('hc-bi-tour-v1',true);el.querySelectorAll('.hcb-luz').forEach(e=>e.classList.remove('hcb-luz'));return;}
  const [area,txt]=PASSOS[i],alvo=el.querySelector(`[data-hcb-area="${area}"]`);el.querySelectorAll('.hcb-luz').forEach(e=>e.classList.remove('hcb-luz'));alvo?.classList.add('hcb-luz');
  const d=document.createElement('div');d.id='hcb-tour';d.className='hcb-dica';const f=foto();
  d.innerHTML=`${f?`<img alt="" src="${f}">`:''}<div><b>Renata · ${i+1} de ${PASSOS.length}</b><div>${esc(txt)}</div><div class="hcb-dp"><button type="button" class="hcb-b2" data-x>Pular</button><button type="button" class="hcb-b1" data-p>${i<PASSOS.length-1?'Próximo ▶':'Entendi ✓'}</button></div></div>`;
  document.body.append(d);const r=alvo?.getBoundingClientRect();if(r){d.style.top=Math.min(innerHeight-220,r.bottom+12)+'px';d.style.left=Math.max(16,Math.min(innerWidth-476,r.left+20))+'px';}
  d.querySelector('[data-p]').onclick=()=>miniTour(el,i+1);d.querySelector('[data-x]').onclick=()=>miniTour(el,PASSOS.length);}

 /* ---------- registro e ícone ---------- */
 const R=window.HC_APPS;if(R){R.bi={nome:'Painel BI',icone:'bi',render:renderBi};try{if(!nav.some(x=>x[0]==='bi'))nav.push(['bi','Painel BI','bi']);}catch{}}
 function icone(){const b=document.querySelector('.hcd-ic[data-hcd-app="bi"]');if(!b)return;const ok=window.hcEhPleno();b.classList.toggle('trava',!ok);b.querySelector('.hcd-cad')?.toggleAttribute('hidden',ok);
  /* presente de pleno: na 1ª vez que o computador aparece depois da promoção */
  if(ok&&!getL('hc-bi-presente-v1',false)&&!document.body.classList.contains('hct-on')&&!document.body.classList.contains('hcd-janela')&&!document.getElementById('hcb-presente')){
   try{const f=window.frameElement;if(f&&!f.getClientRects().length)return;}catch{}
   const r=b.getBoundingClientRect(),d=document.createElement('div');d.id='hcb-presente';d.className='hcb-dica';const ft=foto();
   d.innerHTML=`${ft?`<img alt="" src="${ft}">`:''}<div><b>Seu presente de pleno 🎁</b><div>Lembra daquele ícone trancado? Agora ele é seu. No <b>Painel BI</b> você junta os números num painel só, com gráficos e filtros. Vem que eu te mostro em três passos.</div><div class="hcb-dp"><button type="button" class="hcb-b2" data-x>Depois</button><button type="button" class="hcb-b1" data-p>Me mostra ▶</button></div></div>`;
   document.body.append(d);d.style.top=Math.max(16,r.top)+'px';d.style.left=(r.right+24)+'px';b.classList.add('hcb-brilho');
   const fecha=()=>{d.remove();b.classList.remove('hcb-brilho');setL('hc-bi-presente-v1',true);};
   d.querySelector('[data-x]').onclick=fecha;d.querySelector('[data-p]').onclick=()=>{fecha();window.hcDesk?.abrir('bi');};}}
 setInterval(icone,1200);icone();
})();
