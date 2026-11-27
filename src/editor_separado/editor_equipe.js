/* Editor separado do Hook & Commit — parte 2: EQUIPE (o coração do editor).
   Para cada NPC: lugar e direção, animação com prévia (tocar, pausar, velocidade), objeto na mão (qual, mão, distância,
   lado, altura, giro, tamanho), "só este NPC" ou "com todos". O objeto na mão é guardado por NPC e por animação. */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),3200);};
 /* nomes da história e retratos */
 const ID={Helena:'helena',Marcos:'marcos','Patrícia':'patricia',Renata:'renata','Sérgio':'sergio',Arnaldo:'arnaldo',Eduardo:'eduardo',Roberto:'roberto',Diego:'diego',Tereza:'tereza','Secretária':'lucia','Apoio 1':'caio','Apoio 2':'bianca',Recepcionista:'camila',Diarista:'lourdes'};
 const NOME={'Secretária':'Lúcia','Apoio 1':'Caio','Apoio 2':'Bianca',Recepcionista:'Camila',Diarista:'Lourdes'};
 const CARGO={Helena:'Coordenadora',Marcos:'TI','Patrícia':'Atendimento',Renata:'Recursos Humanos','Sérgio':'Operações',Arnaldo:'Dono',Eduardo:'Diretor-geral',Roberto:'Comercial',Diego:'Marketing',Tereza:'Financeiro','Secretária':'Secretária','Apoio 1':'Apoio','Apoio 2':'Apoio',Recepcionista:'Recepção',Diarista:'Limpeza'};
 const retrato=n=>{try{return globalThis.HC_CAMPAIGN_PORTRAITS?.[ID[n]]?.neutro||'';}catch{return '';}};
 const CLIPE={typing:['⌨️','Digitar'],idle:['🧍','Parado'],walk:['🚶','Andar'],drink:['☕','Café sentado'],drink_pe:['☕','Café em pé'],reach:['🤲','Pegar'],fala:['💬','Falar sentado'],fala_pe:['💬','Falar em pé'],celular_pe:['📱','Celular'],xerox:['🖨️','Xerox'],procurar:['🗄️','Arquivo'],sim:['👍','Sim'],nao:['👎','Não'],palmas:['👏','Palmas'],palmas_pe:['👏','Palmas em pé'],sit:['🪑','Sentar'],rise:['⬆️','Levantar'],telefone:['☎️','Telefone'],telefone_pe:['☎️','Telefone em pé'],botao:['🔘','Botão'],pano:['🧽','Pano'],varrer:['🧹','Varrer'],esfregar:['🧽','Esfregar'],empurrar:['🛒','Empurrar']};
 const clipeNome=c=>CLIPE[c]||['🎬',c];
 /* objetos de mão sugeridos (procura no catálogo pelo nome) */
 /* [ícone, nome, busca, id preferido, tamanho inicial]. Celular: "Phone" (asset-266) é o smartphone (14×30×2 cm, metade = tamanho real);
    "Office Phone" é telefone de mesa e não serve (David, 26/11) */
 const MAOS=[['📱','Celular',/^phone$/i,'asset-266',.5],['📄','Papel',/paper|folha|papel/i],['📁','Pasta',/folder|pasta|binder|fich/i],['☕','Xícara',/mug|cup|xícara|xicara|caneca/i],['🥤','Lata',/can|lata|refri/i],['📕','Livro',/book|livro/i]];

 let modo='cenario',sel=null,maos={},carregou=false;
 const anim={nome:null,clip:'typing',t0:performance.now()/1000,vel:1,pausado:false,tp:0,tempo(){return this.pausado?this.tp:(performance.now()/1000-this.t0)*this.vel;}};

 function esperar(){if(!document.body.classList.contains('hce')||!ed()){setTimeout(esperar,600);return;}montar();}
 setTimeout(esperar,800);

 function montar(){
  const esq=document.createElement('div');esq.className='hce hce-esq hce-eq';esq.id='hce-eq-esq';
  const dir=document.createElement('div');dir.className='hce hce-dir hce-eq';dir.id='hce-eq-dir';
  document.body.append(esq,dir);
  /* abas de baixo: Equipe passa a funcionar */
  /* [3a] modos de baixo: Cenário, Equipe e Vida (a Vida ouve o evento "hce-modo") */
  window.hceModo=m=>{trocar(m);window.dispatchEvent(new CustomEvent('hce-modo',{detail:m}));};
  for(const b of document.querySelectorAll('.hce-modo')){if(!b.dataset.modo)continue;b.disabled=false;b.removeAttribute('title');b.onclick=()=>window.hceModo(b.dataset.modo);}
  /* salvar também guarda o que vive só no editor (objeto na mão por NPC e animação) */
  document.querySelector('.hce-topo [data-acao="salvar"]')?.addEventListener('click',salvarEquipe);
  carregarEquipe();
  /* clique no chão com "Mudar lugar" ligado: o NPC vai para lá */
  const cv=root().querySelector('canvas');
  cv.addEventListener('pointerdown',e=>{if(modo!=='equipe'||!lugarAtivo||!sel)return;e.stopImmediatePropagation();e.preventDefault();
   const E=ed(),g=E.pontoNoChao(e.clientX,e.clientY),n=npc();if(!g||!n)return;n.placement={...n.placement,x:+g.x.toFixed(3),z:+g.z.toFixed(3)};E.salvarRascunho();lugarAtivo=false;try{E.updateStudioUi?.();}catch{}aviso('📍 '+mostra(sel)+' mudou de lugar. Ajuste a direção em "Posição dos NPCs".');desenharDir();},true);
 }
 let lugarAtivo=false;
 const mostra=n=>NOME[n]||n;
 const npc=()=>ed()?.npcsLista?.().find(n=>n.name===sel);
 function trocar(m){modo=m;document.body.classList.toggle('hce-m-equipe',m==='equipe');
  for(const b of document.querySelectorAll('.hce-modo'))b.classList.toggle('at',b.dataset.modo===m);
  if(m!=='cenario'){try{ed().state.sel=null;}catch{}}
  const d=$('#hce-dica');if(d)d.textContent=m==='equipe'?'💡 Escolha uma pessoa, uma animação e veja na hora · "Só esta pessoa" esconde os outros':'💡 Clique num objeto para mexer · arraste para mover · Shift solta da grade · Ctrl+Z desfaz';
  if(m==='equipe'){const E=ed();E.state.sel=null;desenharEsq();if(!sel){const l=E.npcsLista();if(l.length)escolher(l[0].name);}else{aplicarAnim();desenharDir();}}
  else{root().hceAnim=null;root().hceSolo=null;root().hceMao=null;lugarAtivo=false;}
 }
 function desenharEsq(){const E=ed(),box=$('#hce-eq-esq'),lista=E.npcsLista();
  box.innerHTML=`<div class="hce-tit">🧑‍💼 Equipe <span class="hce-sub" style="margin-left:auto">${lista.length} pessoas</span></div>
   <div class="hce-eq-lista">${lista.map(n=>`<button class="hce-np ${n.name===sel?'at':''}" data-np="${esc(n.name)}">${retrato(n.name)?`<img alt="" src="${retrato(n.name)}">`:'<span class="hce-np-sem">'+esc(mostra(n.name)[0])+'</span>'}<span><b>${esc(mostra(n.name))}</b><small>${esc(CARGO[n.name]||'')} · ${(n.floor||0)?'2º andar':'térreo'}</small></span>${root().hceSolo&&root().hceSolo!==n.name?'<em title="escondido">🙈</em>':'<em>👁</em>'}</button>`).join('')}</div>`;
  box.querySelectorAll('[data-np]').forEach(b=>b.onclick=()=>escolher(b.dataset.np));
 }
 function escolher(nome){sel=nome;lugarAtivo=false;const E=ed(),n=npc();if(!n)return;
  try{const s=document.getElementById('hc-npc-select');if(s&&s.value!==nome&&[...s.options].some(o=>o.value===nome)){s.value=nome;s.dispatchEvent(new Event('change',{bubbles:true}));}}catch{}   /* [pacote] o painel antigo segue a pessoa escolhida */
  /* vai para o andar dele e aproxima a câmera */
  const sup=E.cF()?.name==='superior';if(!!(n.floor||0)!==sup){root().querySelector('#hc-floor')?.click();}
  try{E.focar(n.placement.x,n.placement.y||0,n.placement.z);}catch{}
  const clips=Object.keys(E&&root().hcNpcModels.get(nome)?.meta?.clips||{});anim.clip=clips.includes('typing')?'typing':clips[0]||'idle';
  if(root().hceSolo)root().hceSolo=nome;aplicarAnim();desenharEsq();desenharDir();}
 function aplicarAnim(){anim.nome=sel;anim.t0=performance.now()/1000;anim.tp=0;root().hceAnim=anim;try{root().hcNpcModels.get(sel)?.carregar?.(anim.clip);}catch{}aplicarMao();}
 function cfgMao(){return (maos[sel]||{})[anim.clip]||null;}
 function aplicarMao(){const c=cfgMao();root().hceMao=c&&c.objeto?{nome:sel,...c}:null;}
 const duracao=()=>{try{return root().hcNpcModels.get(sel)?.meta?.clips?.[anim.clip]?.duration||0;}catch{return 0;}};
 function desenharDir(){
  const E=ed(),n=npc(),box=$('#hce-eq-dir');if(!n){box.innerHTML='';return;}
  const clips=Object.keys(root().hcNpcModels.get(sel)?.meta?.clips||{}),c=cfgMao()||{},graus=((Math.round((n.placement.angle||0)*180/Math.PI)%360)+360)%360;
  const solo=root().hceSolo===sel;
  const barra=(id,rot,v,min,max,passo,un)=>`<div class="hce-campo"><label>${rot}<b id="${id}-v">${(+v).toFixed(un==='°'?0:2).replace('.',',')} ${un}</b></label><input type="range" id="${id}" min="${min}" max="${max}" step="${passo}" value="${v}"></div>`;
  const favs=(window.hceFavoritos?.()||[]).map(id=>(E.catalog||[]).find(o=>o.id===id)).filter(Boolean);const objs=(E.catalog||[]).filter(o=>!/case|shelf|estante|prateleira|rack|cabinet/i.test(o.name)&&(!o.size||Math.max(...o.size)<.5)),   /* [pacote] só objetos de mão: "Livro" pegava a estante (David, 27/11) */achados=MAOS.map(([ic,nm,re,id])=>{const it=(id&&objs.find(o=>o.id===id))||objs.find(o=>re.test(o.name));return it?[ic,nm,it.id]:null;}).filter(Boolean);
  box.innerHTML=`<div class="hce-eq-cab">${retrato(sel)?`<img alt="" src="${retrato(sel)}">`:''}<div><div class="hce-tit">${esc(mostra(sel))}</div><div class="hce-sub">${esc(CARGO[sel]||'')} · ${(n.floor||0)?'2º andar':'térreo'} · 🔒 identidade da história</div></div></div>
   <div class="hce-linha"><button class="hce-bt ${solo?'verde':'cinza'}" data-e="solo">${solo?'👁 Só '+esc(mostra(sel))+' (ligado)':'👁 Só '+esc(mostra(sel))}</button><button class="hce-bt cinza" data-e="todos">👥 Com todos</button></div>
   <div class="hce-tit">🎬 Animação</div>
   <div class="hce-anis">${clips.map(k=>{const [ic,nm]=clipeNome(k);return `<button class="hce-an ${k===anim.clip?'at':''}" data-clip="${esc(k)}"><span>${ic}</span>${esc(nm)}</button>`;}).join('')}</div>
   <div class="hce-player"><button data-e="inicio" title="Do começo">⏮</button><button data-e="play" title="Tocar / pausar">${anim.pausado?'▶':'⏸'}</button><div class="hce-barra"><i id="hce-prog"></i></div><button data-e="vel" title="Velocidade">${anim.vel}×</button></div>
   <div class="hce-tit">✋ Na mão <span class="hce-sub" style="margin-left:auto">nesta animação</span></div>
   <div class="hce-linha"><button class="hce-mao ${!c.objeto?'at':''}" data-obj="">nada</button>${achados.map(([ic,nm,id])=>`<button class="hce-mao ${c.objeto===id?'at':''}" data-obj="${esc(id)}">${ic} ${esc(nm)}</button>`).join('')}${favs.map(o=>`<button class="hce-mao ${c.objeto===o.id?'at':''}" data-obj="${esc(o.id)}">⭐ ${esc((window.hceApelidoCatalogo?.(o.id)||o.name).replace(/_/g,' ').slice(0,18))}</button>`).join('')}<button class="hce-mao" data-e="outro" title="Escolher qualquer objeto do catálogo">＋ outro</button></div>
   ${c.objeto?`<div class="hce-card"><div class="hce-pil" style="align-self:flex-start"><button data-mao="esq" class="${c.mao==='esq'?'at':''}">✋ Esquerda</button><button data-mao="dir" class="${c.mao!=='esq'?'at':''}">Direita 🤚</button></div>
    ${barra('hce-m-frente','Mais perto ↔ mais longe',c.frente||0,-.3,.3,.005,'m')}${barra('hce-m-lado','Para o lado',c.lado||0,-.3,.3,.005,'m')}${barra('hce-m-altura','Mais alto ↕ mais baixo',c.altura||0,-.3,.3,.005,'m')}
    ${barra('hce-m-giro','Girar',c.giro||0,-180,180,5,'°')}${barra('hce-m-escala','Tamanho',c.escala||1,.1,2,.05,'×')}</div>`:''}
   <div class="hce-tit">📍 Lugar</div>
   <div class="hce-card"><button class="hce-bt ${lugarAtivo?'ouro':'cinza'}" data-e="lugar">${lugarAtivo?'👆 Agora clique no chão…':'📍 Mudar lugar (clique no chão)'}</button>
    <div class="hce-sub">X, Y, Z e direção: nos campos de "Posição dos NPCs", logo abaixo.</div></div>`;
  box.querySelectorAll('[data-clip]').forEach(b=>b.onclick=()=>{anim.clip=b.dataset.clip;anim.pausado=false;aplicarAnim();desenharDir();});
  box.querySelectorAll('[data-obj]').forEach(b=>b.onclick=()=>{const id=b.dataset.obj||null,pad=MAOS.find(m=>m[3]===id);mudaMao(pad?{objeto:id,escala:pad[4]}:{objeto:id});});
  box.querySelectorAll('[data-mao]').forEach(b=>b.onclick=()=>mudaMao({mao:b.dataset.mao}));
  box.querySelectorAll('[data-e]').forEach(b=>b.onclick=()=>botao(b.dataset.e));
  for(const [id,ch] of [['hce-m-frente','frente'],['hce-m-lado','lado'],['hce-m-altura','altura'],['hce-m-giro','giro'],['hce-m-escala','escala']]){const i=$('#'+id);if(!i)continue;
   i.oninput=()=>{const v=+i.value;$('#'+id+'-v').textContent=v.toFixed(ch==='giro'?0:2).replace('.',',')+(ch==='giro'?' °':ch==='escala'?' ×':' m');mudaMao({[ch]:v},true);};}
  const a=$('#hce-p-ang');if(a)a.oninput=()=>{const n2=npc();n2.placement={...n2.placement,angle:+a.value*Math.PI/180};$('#hce-p-ang-v').textContent=a.value+' °';};
  if(a)a.onchange=()=>ed().salvarRascunho();
  const y=$('#hce-p-y');if(y){y.oninput=()=>{const n2=npc();n2.placement={...n2.placement,y:+y.value};$('#hce-p-y-v').textContent=(+y.value).toFixed(2).replace('.',',')+' m';};y.onchange=()=>ed().salvarRascunho();}
 }
 function mudaMao(p,leve){(maos[sel]??={})[anim.clip]={mao:'dir',frente:0,lado:0,altura:0,giro:0,escala:1,...((maos[sel]||{})[anim.clip]||{}),...p};
  if(p.objeto===null)delete maos[sel][anim.clip];aplicarMao();if(!leve)desenharDir();}
 function botao(e){
  if(e==='solo'){root().hceSolo=root().hceSolo===sel?null:sel;desenharEsq();desenharDir();}
  else if(e==='todos'){root().hceSolo=null;desenharEsq();desenharDir();}
  else if(e==='inicio'){anim.t0=performance.now()/1000;anim.tp=0;}
  else if(e==='play'){if(anim.pausado){anim.t0=performance.now()/1000-anim.tp/anim.vel;anim.pausado=false;}else{anim.tp=anim.tempo();anim.pausado=true;}desenharDir();}
  else if(e==='vel'){const t=anim.tempo();anim.vel=anim.vel===1?.5:anim.vel===.5?2:1;anim.t0=performance.now()/1000-t/anim.vel;desenharDir();}
  else if(e==='lugar'){lugarAtivo=!lugarAtivo;desenharDir();}
  else if(e==='outro'){escolherOutro();}
 }
 /* [pacote] "＋ outro": janela com miniaturas e busca de TODOS os objetos; ⭐ guarda como atalho (David, 27/11) */
 function escolherOutro(){window.hceEscolherObjeto(id=>mudaMao({objeto:id}));}
 /* barra de progresso da animação */
 (function loop(){try{const p=$('#hce-prog'),d=duracao();if(p&&d)p.style.width=Math.min(100,(anim.tempo()%d)/d*100)+'%';
  /* no editor o jogo fica pausado e só redesenha quando algo muda: na Equipe a animação precisa de quadro novo sempre */
  const R=root();if(R&&document.body.classList.contains('hce-m-equipe'))R.hcRedesenhar=true;}catch{}requestAnimationFrame(loop);})();

 /* ---------- guardar: banco da página (o Claude lê) ---------- */
 async function banco(){try{return window.claude?.use?await claude.use('db'):null;}catch{return null;}}
 async function salvarEquipe(){const db=await banco();if(!db)return;try{await db.doc('equipe/maos').set({dados:JSON.stringify(maos),quando:new Date().toISOString()});}catch{}}
 async function carregarEquipe(){const db=await banco();if(!db||carregou)return;carregou=true;try{const s=await db.doc('equipe/maos').get();if(s.exists)maos=JSON.parse(s.data().dados||'{}');}catch{}}
})();
