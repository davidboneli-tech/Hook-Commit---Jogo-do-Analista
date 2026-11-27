/* [1.2.0] Computador novo: área de trabalho com ícones, janelas e barra de baixo.
   Fica por cima da estação antiga: cada ícone abre a tela que já existia (go(v)) dentro de uma janela.
   Dados de "O que fazer agora", nível e equipe vêm da campanha (root.hcCampaign.painel). */
(()=>{
 const raiz=()=>{try{return window.parent.document.getElementById('hc-integrated');}catch{return null;}};
 const camp=()=>raiz()?.hcCampaign||null;
 const SVG={
  tasks:'<path d="M9 6h11M9 12h11M9 18h11"/><path d="M3.5 6l1.5 1.5L7.5 5M3.5 12l1.5 1.5 2.5-2.5"/><circle cx="5" cy="18" r="1.2"/>',
  hookzap:'<path d="M4 18.5l1.3-3.6A8 8 0 1 1 8.6 18z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.6-2-1-1 .9c-.9-.4-1.9-1.4-2.3-2.3l.9-1-1-2z" fill="#fff" stroke="none"/>',
  inbox:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
  files:'<path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
  analysis:'<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
  sql:'<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6"/>',
  log:'<path d="M4 4h16v16H4zM4 9h16M9 9v11"/>',
  team:'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.5c3 0 6 1.8 6 5"/>',
  notas:'<path d="M6 3h9l4 4v14H6z"/><path d="M9 11h7M9 15h7M9 7h4"/>',
  manual:'<path d="M4 5h6a3 3 0 0 1 2 1 3 3 0 0 1 2-1h6v14h-6a2 2 0 0 0-2 1 2 2 0 0 0-2-1H4z"/><path d="M12 6v14"/>',
  bi:'<path d="M4 19V5M4 19h16M8 15v-4M12 15V8M16 15v-6"/>',
  career:'<path d="M4 20h16M6 16l4-5 4 3 5-7"/><circle cx="19" cy="7" r="1.5"/>',
  agenda:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  home:'<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
  historia:'<path d="M6 3h11a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6z"/><path d="M6 3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2M9 8h7M9 12h7M9 16h4"/>'};
 /* id → [nome, cor, trava] ; trava: 'breve' = chega numa próxima versão, 'pleno' = abre no cargo pleno */
 const APPS={tasks:['Tarefas','#e6ad2a'],hookzap:['HookZap','#fff'],inbox:['E-mail','#3f7fbf'],files:['Arquivos','#5f8460'],
  analysis:['Editor Python','#2a4059'],sql:['Console SQL','#336791'],log:['Visualizar log','#8a5fb0','breve'],team:['Equipe','#d1683d'],
  notas:['Notas','#c9a33d','breve'],manual:['Manual','#6b7d8f'],bi:['Painel BI','#4a8f8a','pleno'],career:['Minha carreira','#b8964f'],agenda:['Agenda','#8a5fb0'],home:['Início','#2a4059'],historia:['História','#b5622b']};
 const ICONES=['historia','tasks','hookzap','inbox','files','analysis','sql','log','team','notas','manual','bi'];
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const logo=document.querySelector('.hc-workstation-logo')?.src||'';
 /* o HookZap usa o símbolo próprio da Hook & Commit (os dois elos da logo), recortado da logo oficial */
 let SIMBOLO='';
 const svg=(k,extra='')=>k==='hookzap'?`<img class="hcd-simbolo" alt="" src="${SIMBOLO}">`:`<svg viewBox="0 0 24 24" ${extra}>${SVG[k]||SVG.home}</svg>`;
 function recortaSimbolo(){const im=new Image();im.onload=()=>{try{const k=im.naturalWidth/1931,c=document.createElement('canvas');c.width=c.height=240;const g=c.getContext('2d');   /* logo da estação: 1931×394, símbolo em x 0–430 */
   g.drawImage(im,0,0,430*k,394*k,10,20,220,202);SIMBOLO=c.toDataURL('image/png');
   document.querySelectorAll('img.hcd-simbolo').forEach(i=>i.src=SIMBOLO);}catch{}};im.src=logo;}
 const aviso=m=>{try{toast(m);}catch{}};
 let recentes=[],ultimoPainel=null;

 /* ---------- montagem ---------- */
 const desk=document.createElement('div');desk.id='hc-desk';
 desk.innerHTML=`<img class="hcd-logo" alt="" src="${logo}"><div class="hcd-slogan">Seu computador de trabalho</div>
  <div class="hcd-icones" role="toolbar" aria-label="Aplicativos">${ICONES.map(k=>{const [n,c,t]=APPS[k];return `<button type="button" class="hcd-ic ${t?'trava':''}" data-hcd-app="${k}" title="${esc(n)}"><div class="q" style="background:${c}">${svg(k)}</div><span>${esc(n)}</span>${t==='pleno'?'<em class="hcd-cad">Pleno</em>':t==='breve'?'<em class="hcd-cad" style="background:#8a8475">em breve</em>':''}</button>`;}).join('')}</div>
  <div class="hcd-widgets"><section class="hcd-wid" id="hcd-agora"></section><section class="hcd-wid" id="hcd-nivel"></section><section class="hcd-wid" id="hcd-equipe"></section></div>`;
 document.body.prepend(desk);
 const barra=document.createElement('div');barra.id='hcd-barra';
 barra.innerHTML=`<button type="button" class="hcd-ini" data-hcd-inicio title="Mostrar a área de trabalho"><img class="hcd-simbolo" alt="" src="">Início</button><div class="hcd-abas"></div>
  <div class="hcd-dir"><div class="hcd-foco" id="hcd-foco"></div><button type="button" class="hcd-sbtn" data-hcd-pref title="Preferências">⚙</button><button type="button" class="hcd-sbtn" data-hcd-salvar>Salvar</button><div class="hcd-relo" id="hcd-relo"><b>--:--</b><small></small></div><button type="button" class="hcd-sbtn hcd-sair" data-hcd-sair>Levantar da mesa</button></div>`;
 document.body.append(barra);
 const main=document.querySelector('main.main');
 const jbar=document.createElement('div');jbar.id='hcd-jbar';
 jbar.innerHTML=`<div class="q"></div><b></b><small></small><div class="hcd-ctr"><button type="button" data-hcd-min title="Minimizar">–</button><button type="button" data-hcd-max title="Maximizar">▢</button><button type="button" class="x" data-hcd-fechar title="Fechar">✕</button></div>`;
 main?.prepend(jbar);

 /* ---------- janelas ---------- */
 const visao=v=>v==='home'?'tasks':v;
 function titulo(v){const [n,c0]=APPS[v]||[v,'#2a4059'],c=v==='hookzap'?'#5f8460':c0;main?.style.setProperty('--hcd-jan',c);jbar.querySelector('.q').innerHTML=svg(v);jbar.querySelector('b').textContent=n;
  let sub='';try{if(v==='hookzap'){const u=zapEngine.unread();sub=u?u+' não lida'+(u>1?'s':''):'';}}catch{}
  jbar.querySelector('small').textContent=sub?'· '+sub:'';}
 function mostrar(v){v=visao(v);document.body.classList.add('hcd-janela');recentes=[v,...recentes.filter(x=>x!==v)].slice(0,4);titulo(v);abas();}
 function fechar(){document.body.classList.remove('hcd-janela');abas();pintar(true);}
 function abrir(k){const [n,,t]=APPS[k]||[];
  if(t==='breve'){aviso(n+' chega numa próxima atualização do computador.');return;}
  if(t==='pleno'){aviso('O Painel BI abre quando você chegar a analista pleno.');return;}
  /* Editor Python: abre o código da tarefa em andamento; sem tarefa com código, abre a tela Analisar */
  if(k==='analysis'){try{const p=camp()?.painel?.();if(p?.agora?.tipo==='tarefa'){const r=camp().painelAcao();if(r)k=r;else return;}}catch{}}
  if(k==='tasks'&&!window.hcTarefas){try{camp()?.workspace?.();}catch{}}   /* painel de tarefas da campanha ainda não montado */
  if(typeof go==='function')go(k);}
 /* toda troca de tela (ícone, link interno ou a campanha chamando go) abre a janela */
 if(typeof go==='function'){const orig=go;window.go=function(v){const r=orig.apply(this,arguments);try{if(typeof nav!=='undefined'&&nav.some(x=>x[0]===v))mostrar(v);}catch{}return r;};}
 function abas(){const aberta=document.body.classList.contains('hcd-janela')?visao(typeof current!=='undefined'?current:''):null;
  barra.querySelector('.hcd-abas').innerHTML=recentes.map(k=>`<button type="button" class="hcd-aba ${k===aberta?'at':''}" data-hcd-aba="${k}">${k==='hookzap'?`<img class="hcd-simbolo" alt="" src="${SIMBOLO}">`:`<i style="background:${APPS[k]?.[1]||'#2a4059'}"></i>`}${esc(APPS[k]?.[0]||k)}</button>`).join('');}

 /* ---------- widgets ---------- */
 const pontos=n=>'<span class="hcd-cor">'+Array.from({length:6},(_,i)=>`<i class="${i<n?'':'v'}"></i>`).join('')+'</span>';
 const foto=(src,nome)=>src?`<img alt="" src="${src}">`:`<span class="hcd-sem" style="display:grid;place-items:center;color:#fff;font-weight:800;font-size:22px">${esc((nome||'?')[0])}</span>`;
 function pintar(forcar){
  let p=null;try{p=camp()?.painel?.();}catch{}
  const chave=p?JSON.stringify([p.agora,p.nivel,p.equipe.map(e=>[e.id,e.pontos]),p.zap]):'x';
  badges(p);relogio();
  if(!forcar&&chave===ultimoPainel)return;ultimoPainel=chave;
  const ag=document.getElementById('hcd-agora'),nv=document.getElementById('hcd-nivel'),eq=document.getElementById('hcd-equipe');
  if(!p){ag.innerHTML='<div class="hcd-tit">O que fazer agora</div><div class="hcd-texto">Abra Tarefas para ver os pedidos da equipe.</div><button type="button" class="hcd-btn" data-hcd-app="tasks">Abrir Tarefas</button>';nv.hidden=eq.hidden=true;return;}
  const a=p.agora;
  ag.innerHTML=`<div class="hcd-tit">O que fazer agora</div><div class="hcd-ped">${foto(a.foto,a.quemNome)}<div><b>${esc(a.titulo)}</b><small>${esc(a.rotulo)}</small></div></div>
   ${a.texto?`<div class="hcd-texto">${esc(a.texto)}</div>`:'<div style="height:12px"></div>'}${a.tags?.length?`<div class="hcd-tags">${a.tags.map(([t,c])=>`<span class="hcd-pill ${c||''}">${esc(t)}</span>`).join('')}</div>`:''}
   <button type="button" class="hcd-btn" data-hcd-agora>${esc(a.botao)}</button>`;
  const n=p.nivel;nv.hidden=false;
  nv.innerHTML=`<div class="hcd-nv"><b>${esc(n.cargo)}</b><span>${n.feitas} / ${n.total} entregas</span></div><div class="hcd-barra-xp"><div style="width:${n.total?Math.round(100*n.feitas/n.total):0}%"></div></div>
   <div style="font-size:13px;color:#5c6b7a">${n.proximo?`Faltam <b>${Math.max(0,n.total-n.feitas)}</b> entregas para <b>${esc(n.proximo)}</b>`:'Você chegou ao último cargo.'}</div>
   <div class="hcd-med">${Array.from({length:6},(_,i)=>{const c=p.conquistas[i];return c?`<i title="${esc(c)}">🏅</i>`:'<i class="off">?</i>';}).join('')}</div>`;
  nv.style.cursor='pointer';nv.dataset.hcdApp='career';
  eq.hidden=!p.equipe.length;
  eq.innerHTML=`<div class="hcd-tit">Equipe hoje</div><div class="hcd-pes">${p.equipe.map(e=>`<button type="button" class="hcd-p" data-hcd-app="team" title="${esc(e.nome)} · ${esc(e.registro)}">${foto(e.foto,e.nome)}${esc(e.nome.split(' ')[0])}${pontos(e.pontos)}</button>`).join('')}</div>`;
 }
 function badges(p){
  const conta={tasks:p&&['tarefa','nova','integracao'].includes(p.agora?.tipo)?1:0};
  try{conta.hookzap=zapEngine.unread();}catch{conta.hookzap=0;}
  for(const b of desk.querySelectorAll('[data-hcd-app]')){if(!b.classList.contains('hcd-ic'))continue;const k=b.dataset.hcdApp,n=conta[k]||0;let e=b.querySelector('.hcd-badge');
   if(n&&!e){e=document.createElement('div');e.className='hcd-badge';b.append(e);}if(e){e.textContent=n;e.hidden=!n;}}
  const f=document.getElementById('hcd-foco');if(p)f.innerHTML=`Entregas: <b>${p.entregues}</b>`;else f.textContent='';
 }
 function relogio(){try{const t=window.parent.document.querySelector('.hc-computer-clock')?.textContent||'';const m=t.match(/(\d{1,2}:\d{2})/);const r=document.getElementById('hcd-relo');
  r.querySelector('b').textContent=m?m[1]:'--:--';r.querySelector('small').textContent=t.replace(m?.[1]||'','').replace(/[·\s]+$/,'').trim();}catch{}}
 const barraFora=re=>{try{return [...window.parent.document.querySelectorAll('.hc-computer-bar button')].find(b=>re.test(b.textContent));}catch{return null;}};

 /* ---------- cliques ---------- */
 document.addEventListener('click',e=>{const t=e.target.closest('[data-hcd-app],[data-hcd-aba],[data-hcd-inicio],[data-hcd-fechar],[data-hcd-min],[data-hcd-max],[data-hcd-agora],[data-hcd-salvar],[data-hcd-sair],[data-hcd-pref]');if(!t)return;
  e.preventDefault();e.stopPropagation();
  if(t.dataset.hcdApp)return abrir(t.dataset.hcdApp);
  if(t.dataset.hcdAba)return abrir(t.dataset.hcdAba);
  if(t.hasAttribute('data-hcd-inicio')||t.hasAttribute('data-hcd-min'))return fechar();
  if(t.hasAttribute('data-hcd-fechar')){recentes=recentes.filter(x=>x!==visao(current));return fechar();}
  if(t.hasAttribute('data-hcd-max'))return document.body.classList.toggle('hcd-max');
  if(t.hasAttribute('data-hcd-salvar')){const b=barraFora(/Salvar/);b?b.click():aviso('O jogo salva sozinho ao fim de cada entrega.');return;}
  if(t.hasAttribute('data-hcd-sair')){barraFora(/Voltar ao escrit/)?.click();return;}
  if(t.hasAttribute('data-hcd-pref')){document.getElementById('settings')?.click();return;}
  if(t.hasAttribute('data-hcd-agora')){let r=null;try{r=camp()?.painelAcao?.();}catch{}if(r)abrir(r);return;}
 },true);
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('hcd-janela')&&!document.querySelector('dialog[open]')){e.stopPropagation();fechar();}},true);

 /* começa na área de trabalho; a integração (tutorial) abre direto em Tarefas, como antes */
 document.body.classList.remove('hcd-janela');
 try{if(camp()?.get?.().onboarding==='tutorial')go('tasks');}catch{}
 recortaSimbolo();pintar(true);setInterval(()=>pintar(false),1500);
 window.hcDesk={abrir,fechar,pintar:()=>pintar(true)};
})();
