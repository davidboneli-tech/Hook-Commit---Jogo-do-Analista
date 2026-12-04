/* Editor separado do Hook & Commit — parte 1: CENÁRIO.
   Usa o motor do próprio jogo (root.hcEdit) e troca só a interface: câmeras de hoje, andares, catálogo com miniaturas,
   objeto escolhido com barrinhas, lista do que há no escritório, salvar no banco da página (Claude lê) e baixar .json. */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const carregando=document.createElement('div');carregando.id='hce-carregando';carregando.innerHTML='🛠️ Abrindo o editor…<small>carregando o escritório (pode levar meio minuto)</small>';
 document.documentElement.append(carregando);

 /* ---------- 1. abrir o jogo direto no modo de edição ---------- */
 let pronto=false;
 const boot=setInterval(()=>{
  try{if(globalThis.hcAbertura&&!hcAbertura.fim)hcAbertura.pular?.();}catch{}
  /* tela "Seu jogador" (janela modal): continuar a partida do editor; se não fechar, fecha */
  const dlg=document.getElementById('hc-player-opening');
  if(dlg?.open)dlg.close();   /* o jogo já roda por trás: a escolha de jogador não é usada no editor */
  const R=root(),E=ed();
  if(R&&E&&R.hcTest?.state?.()?.state){try{if(!E.state.on)E.setEdit(true);}catch{}if(E.state.on&&!pronto){pronto=true;clearInterval(boot);setTimeout(montar,300);}}
 },400);

 /* ---------- utilidades do editor antigo (fica invisível; usamos os comandos dele) ---------- */
 const velho=sel=>root()?.querySelector(sel)||document.querySelector(sel);
 const clicar=sel=>{const b=velho(sel);if(b){b.click();return true;}return false;};
 const marcar=(sel,v)=>{const c=velho(sel);if(c&&c.checked!==v){c.checked=v;c.dispatchEvent(new Event('input',{bubbles:true}));c.dispatchEvent(new Event('change',{bubbles:true}));}};
 const valor=(sel,v)=>{const c=velho(sel);if(c){c.value=String(v);c.dispatchEvent(new Event('input',{bubbles:true}));}};
 /* ---------- nomes em snake_case (pedido do David, 26/11): o catálogo guarda o nome interno (as regras do jogo leem ele);
   o editor mostra o apelido em português e é esse apelido que vai para as peças. Tabela: nomes_snake.py -> window.__hceNomes */
 const NOMES=window.__hceNomes||{apelido:{},pecas:{}};
 const snake=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/([a-z0-9])([A-Z])/g,'$1_$2').replace(/[^A-Za-z0-9]+/g,'_').replace(/^_+|_+$/g,'').toLowerCase().slice(0,80)||'objeto';
 const semCopia=s=>String(s||'').replace(/(\s*\(c[oó]pia\))+$/i,'').trim();
 const apelido=it=>NOMES.apelido[it?.id]||snake(it?.name);
 const todasPecas=()=>(ed()?.floors||[]).flatMap(F=>F.pieces||[]).filter(q=>!q.deleted);
 /* nome livre: "cadeira_azul" se ninguém usa; senão o próximo número (cadeira_azul_02, _03...) */
 function nomeLivre(base,exceto){base=snake(base).replace(/_\d{2}$/,'')||'objeto';const usados=new Set(todasPecas().filter(q=>q!==exceto).map(q=>q.name));
  if(!usados.has(base)&&![...usados].some(n=>n.startsWith(base+'_')&&/^\d{2}$/.test(n.slice(base.length+1))))return base;
  for(let i=2;;i++){const n=base+'_'+String(i).padStart(2,'0');if(!usados.has(n))return n;}}
 window.hceApelidoCatalogo=id=>NOMES.apelido[id]||null;
 window.hceNomeLivre=nomeLivre;
 /* arruma os nomes do que já está no escritório: tira "(cópia)", passa para snake_case em português e numera repetidos */
 function organizarNomes(){
  const E=ed();if(!E?.floors)return 0;const cat=new Map((E.catalog||[]).map(i=>[i.id,i]));
  const lista=[];
  E.floors.forEach((F,fi)=>(F.pieces||[]).forEach(p=>{if(p.deleted)return;const b=semCopia(p.name);let n;
   if(!b)n=p.isWall?'parede':p.isDoor?'porta':'estrutura_do_predio';
   else{const it=cat.get(p.catalogId);n=(it&&b===it.name)?apelido(it):(NOMES.pecas[b]||snake(b));}
   lista.push({p,n,copia:/c[oó]pia\)$/i.test(p.name||'')||String(p.id).startsWith('copy-'),fi});}));
  const grupos=new Map();for(const x of lista){if(!grupos.has(x.n))grupos.set(x.n,[]);grupos.get(x.n).push(x);}
  let mudou=0;const final=new Set(),fila=[];
  for(const [n,g] of grupos){
   /* o original vem antes das cópias */
   g.sort((a,b)=>a.fi-b.fi||a.copia-b.copia||String(a.p.id).localeCompare(String(b.p.id)));
   g.forEach((x,i)=>{x.novo=g.length>1?n+'_'+String(i+1).padStart(2,'0'):n;fila.push(x);});
  }
  /* sem nome repetido entre grupos (ex.: "lixeira_pequena_02" do David e a 2ª "lixeira_pequena"): quem vem depois pega o próximo número */
  for(const x of fila){let novo=x.novo;if(final.has(novo)){const b=novo.replace(/_\d{2}$/,'');for(let i=2;final.has(novo)||grupos.has(novo);i++)novo=b+'_'+String(i).padStart(2,'0');}
   final.add(novo);if(x.p.name!==novo){x.p.name=novo;mudou++;}}
  if(mudou){try{E.salvarRascunho?.();}catch{}ultimo='';aviso('🏷️ Organizei o nome de '+mudou+' objetos (snake_case). Clique em 💾 Salvar para guardar.');}
  return mudou;
 }
 window.hceOrganizarNomes=organizarNomes;
 let avisoT=0;const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(avisoT);avisoT=setTimeout(()=>a.classList.remove('vis'),3200);};

 /* ---------- 2. montar a interface ---------- */
 const CAMS=[['◤','Isométrica 1'],['◥','Isométrica 2'],['◢','Isométrica 3'],['◣','Isométrica 4'],['⬇','Vista de cima'],['🎥','Câmera livre (WASD anda, botão direito olha)']];
 const ICONE=n=>{const t=n.toLowerCase();for(const [re,e] of [[/cadeira|poltrona|banco/,'🪑'],[/mesa|desk/,'🗃️'],[/planta|vaso|flor/,'🪴'],[/sof/,'🛋️'],[/arquivo|gaveteiro/,'🗄️'],[/estante|prateleira|livro/,'📚'],[/lixeira|lixo/,'🗑️'],[/quadro|pintura|poster/,'🖼️'],[/lumin|lâmpada|luz/,'💡'],[/porta/,'🚪'],[/parede|wall/,'🧱'],[/comput|monitor|pc/,'🖥️'],[/xerox|impressora|copiad/,'🖨️'],[/caf/,'☕'],[/geladeira|frigo/,'🧊'],[/vaso sanit|privada|toilet/,'🚽'],[/pia|torneira/,'🚰'],[/tapete/,'🟫'],[/caixa|box/,'📦']])if(re.test(t))return e;return '📦';};
 let catAtual='Todos',catBusca='',catLimite=60;
 /* [pacote] componentes pequenos (lata, papel, copo, xícara, celular, caneta...): tudo com menos de 45 cm */
 const pequeno=it=>Array.isArray(it.size)&&Math.max(...it.size)<.45&&!/case|shelf|estante|rack|cabinet/i.test(it.name||'');
 function montar(){
  document.body.classList.add('hce');carregando.remove();
  const E=ed();
  /* esconde a interface do editor antigo (fica na página: os comandos dela continuam sendo usados) */
  const esconder=()=>{for(const s of ['.hc-catalog','.hc-hud-panel'])   /* [pacote] o painel antigo (.hc-edit) volta, encaixado na direita (editor_painel.js) */root()?.querySelectorAll(s).forEach(el=>el.style.setProperty('display','none','important'));
   for(const d of document.querySelectorAll('dialog[open]'))if(!d.closest('.hce'))d.close();};   /* sem janelas do jogo (fim de expediente, jogador...) no editor */
  /* guarda: se alguma coisa do jogo tirar do modo de edição, volta para ele */
  /* a tela "Seu jogador" (que o editor fecha) deixa um pedido de pausa ligado; pausado, o jogo não desenha os NPCs */
  const guarda=()=>{esconder();try{const E2=ed();if(E2&&!E2.state.on){E2.setEdit(true);ultimo='';}}catch{}try{for(const m of globalThis.hcPausa?.ativos?.()||[])hcPausa.liberar(m);}catch{}};
  guarda();setInterval(guarda,800);
  const topo=document.createElement('div');topo.className='hce hce-topo';
  topo.innerHTML=`<div class="hce-marca"><img alt="" src="${esc(window.__hceLogo||'')}">Editor<small>Hook &amp; Commit</small><span class="hce-selo" title="Versão do editor de cenário (sobe um número a cada publicação)">versão 26</span></div>
   <div class="hce-pil" id="hce-andar"><button data-andar="0" class="at">🏢 Térreo</button><button data-andar="1">⬆ 2º andar</button></div>
   <div class="hce-pil" title="Chave da sala do sênior: chega na parte 4"><button class="at" disabled>🪑 Sala de hoje</button><button disabled>⭐ Sala do sênior</button></div>
   <div class="hce-cams">${CAMS.map(([ic,t],i)=>`<button class="hce-cam ${i?'':'at'}" data-cam="${i}" title="${esc(t)}">${ic}</button>`).join('')}<button class="hce-cam" data-zoom="-" title="Afastar">➖</button><button class="hce-cam" data-zoom="+" title="Aproximar">➕</button></div>
   <div class="hce-dir-topo"><button class="hce-bt cinza" data-acao="desfazer" title="Ctrl+Z">↶ Desfazer</button><button class="hce-bt cinza" data-acao="baixar" title="Baixar uma cópia de TUDO em .json: cenário, equipe, vida, som, luz, movimento, .glb e seus sons">⬇ .json</button><button class="hce-bt cinza" data-acao="abrir" title="Abrir uma cópia .json (completa ou só do cenário)">⬆</button><button class="hce-bt verde" data-acao="salvar">💾 Salvar</button><button class="hce-bt claude" disabled title="O Claude dentro do editor chega na parte 4">✨ Claude</button></div>`;
  const esq=document.createElement('div');esq.className='hce hce-esq';
  esq.innerHTML=`<div class="hce-tit">📦 Objetos <span class="hce-sub" style="margin-left:auto" id="hce-ncat"></span></div>
   <input class="hce-busca" id="hce-busca" placeholder="🔎 Procurar objeto…" autocomplete="off">
   <div class="hce-chips" id="hce-chips"></div>
   <div class="hce-cat" id="hce-cat"></div>
   <button class="hce-bt ouro" disabled title="Abrir uma pasta inteira de .glb: chega na parte 4">📁 Abrir pasta de .glb</button>
   <div class="hce-sub" style="text-align:center">Arraste um objeto para dentro do escritório</div>`;
  const dir=document.createElement('div');dir.className='hce hce-dir';dir.id='hce-dir';
  const baixo=document.createElement('div');baixo.className='hce hce-baixo';
  baixo.innerHTML=[['🪑','Cenário','cenario',1],['🧑‍💼','Equipe','equipe',0],['🌱','Vida','vida',0]].map(([e,t,m,a])=>`<button class="hce-modo ${a?'at':''}" data-modo="${m}" ${a?'':'disabled title="Abrindo…"'}>${e} ${t}</button>`).join('')+`<div class="hce-dica" id="hce-dica">💡 Clique num objeto para mexer · arraste para mover · Shift solta da grade · Ctrl+Z desfaz</div>`;
  const flut=document.createElement('div');flut.className='hce hce-flut';flut.id='hce-flut';flut.hidden=true;
  flut.innerHTML=`<button data-f="girar" title="Girar 45°">↻</button><button data-f="copiar" title="Copiar">⧉</button><button data-f="trocar" title="Trocar por outro objeto do catálogo (fica no mesmo lugar)">🔁</button><button data-f="travar" title="Travar / destravar">🔒</button><button data-f="apagar" class="x" title="Apagar">🗑️</button>`;
  const av=document.createElement('div');av.className='hce-aviso';av.id='hce-aviso';
  document.body.append(topo,esq,dir,baixo,flut,av);
  window.dispatchEvent(new Event('resize'));
  montarCatalogo();ligar(topo,flut);
  /* recados do editor antigo (ex.: "Sem espaço para girar aqui") aparecem no aviso novo */
  const msg=velho('#hc-edit-msg');if(msg)new MutationObserver(()=>{if(msg.textContent.trim())aviso(msg.textContent.trim());}).observe(msg,{childList:true,characterData:true,subtree:true});
  carregarDoBanco().catch(()=>{}).finally(()=>setTimeout(organizarNomes,300));
  requestAnimationFrame(quadro);
 }

 /* ---------- catálogo ---------- */
 /* [v25] ✕ tirar do catálogo: a lista fica em extras.ocultos (o 💾 do banco guarda); ↩ volta em "🗑 Tirados" */
 const TIR='🗑 Tirados do catálogo';
 const tirados=()=>window.hceExtras?.()?.ocultos||[];
 function itens(){const o=new Set(tirados());return (ed()?.catalog||[]).filter(it=>!it.hiddenCatalog&&!o.has(it.id));}
 function tirar(it,volta){const X=window.hceExtras?.();if(!X)return;const o=new Set(X.ocultos||[]);if(volta)o.delete(it.id);else o.add(it.id);X.ocultos=[...o];window.hceSalvarExtras?.();
  if(volta&&!X.ocultos.length)catAtual='Todos';montarCatalogo();aviso(volta?'↩ "'+apelido(it)+'" voltou ao catálogo':'✕ "'+apelido(it)+'" saiu do catálogo. Para trazer de volta: categoria "'+TIR+'".');}
 function montarCatalogo(){
  const lista=itens(),cont={};for(const it of lista){const c=it.category||'Outros';cont[c]=(cont[c]||0)+1;}
  const PEQ=lista.filter(pequeno).length;cont['🧩 Pequenos']=PEQ;const PR=window.hceProntos?.CAT;if(PR)cont[PR]=window.hceProntos.lista().length;const NT=tirados().length;if(NT)cont[TIR]=NT;const cats=['Todos',...(PR?[PR]:[]),'🧩 Pequenos',...Object.entries(cont).filter(([c])=>c!=='🧩 Pequenos'&&c!==PR&&c!==TIR).sort((a,b)=>b[1]-a[1]).map(x=>x[0]),...(NT?[TIR]:[])];if(!cats.includes(catAtual))catAtual='Todos';
  /* [3a] categorias num menu de uma linha (os botões ocupavam metade da coluna — David, 27/11) */
  $('#hce-chips').innerHTML=`<select class="hce-busca hce-catsel" id="hce-catsel" aria-label="Categoria">${cats.map(c=>`<option value="${esc(c)}" ${c===catAtual?'selected':''}>${c==='Todos'?'🗂️ Todas as categorias':esc(c)+' ('+cont[c]+')'}</option>`).join('')}</select>`;
  $('#hce-catsel').onchange=e=>{catAtual=e.target.value;catLimite=60;desenharItens();};
  $('#hce-busca').oninput=e=>{catBusca=e.target.value.trim().toLowerCase();catLimite=60;desenharItens();};
  desenharItens();
 }
 window.hceRecatalogo=cat=>{if(cat)catAtual=cat;catLimite=60;montarCatalogo();};
 function desenharItens(){
  const E=ed(),box=$('#hce-cat');
  /* ⭐ objetos prontos (com som e luz) */
  if(window.hceProntos&&catAtual===window.hceProntos.CAT){const PR=window.hceProntos,L=PR.lista().filter(o=>!catBusca||String(o.nome).toLowerCase().includes(catBusca));$('#hce-ncat').textContent=L.length+' itens';box.replaceChildren();
   for(const o of L){const it=PR.itemDe(o),b=document.createElement('div');b.className='hce-it hce-it-pronto';b.title=o.nome+' · '+[o.som?'🔊 som':null,o.luzes?.length?'💡 '+o.luzes.length+' luz(es)':null].filter(Boolean).join(' · ');
    if(it&&E.thumb){const c=document.createElement('canvas');try{E.thumb(c,it);}catch{}b.append(c);}const n=document.createElement('span');n.textContent=o.nome;b.append(n);
    const tag=document.createElement('em');tag.textContent=(o.som?'🔊':'')+(o.luzes?.length?'💡':'')||'⭐';b.append(tag);
    const x=document.createElement('button');x.className='hce-it-x';x.title='Tirar dos objetos prontos';x.textContent='✕';x.onpointerdown=e=>e.stopPropagation();x.onclick=e=>{e.stopPropagation();PR.apagar(o);};b.append(x);
    b.addEventListener('pointerdown',e=>PR.arrastar(o,b,e));box.append(b);}
   if(!L.length)box.innerHTML='<div class="hce-vazio" style="grid-column:1/-1"><b>⭐</b>Nenhum objeto pronto ainda. Escolha um objeto, edite som e luz e use "⭐ Guardar" no painel da direita.</div>';return;}
  if(catAtual===TIR){const o=new Set(tirados()),L=(E.catalog||[]).filter(it=>o.has(it.id));$('#hce-ncat').textContent=L.length+' itens';box.replaceChildren();
   for(const it of L){const b=document.createElement('div');b.className='hce-it';b.title=apelido(it)+' (tirado do catálogo)';if(E.thumb){const c=document.createElement('canvas');try{E.thumb(c,it);}catch{}b.append(c);}
    const n=document.createElement('span');n.textContent=apelido(it);b.append(n);const v=document.createElement('button');v.className='hce-it-x hce-it-volta';v.title='Voltar para o catálogo';v.textContent='↩';v.onclick=e=>{e.stopPropagation();tirar(it,true);};b.append(v);box.append(b);}
   return;}
  const busca=snake(catBusca).replace(/_/g,' ');
  const lista=itens().filter(it=>(catAtual==='Todos'||(catAtual==='🧩 Pequenos'?pequeno(it):(it.category||'Outros')===catAtual))&&(!catBusca||(apelido(it)+' '+it.name+' '+(it.category||'')+' '+(it.pack||'')).toLowerCase().includes(catBusca)||apelido(it).replace(/_/g,' ').includes(busca)));
  $('#hce-ncat').textContent=lista.length+' itens';
  box.replaceChildren();
  for(const it of lista.slice(0,catLimite)){
   const b=document.createElement('div');b.className='hce-it';b.title=apelido(it)+(it.size?` · ${it.size.map(n=>(+n).toFixed(2)).join(' × ')} m`:'');
   if(E.thumb){const c=document.createElement('canvas');try{E.thumb(c,it);}catch{}b.append(c);}else{const s=document.createElement('div');s.style.fontSize='30px';s.textContent=ICONE(it.name);b.append(s);}
   const n=document.createElement('span');n.textContent=apelido(it);b.append(n);
   const x=document.createElement('button');x.className='hce-it-x';x.title='Tirar do catálogo (não apaga o que já está no escritório)';x.textContent='✕';x.onpointerdown=e=>e.stopPropagation();x.onclick=e=>{e.stopPropagation();tirar(it);};b.append(x);
   b.addEventListener('pointerdown',e=>{try{E.beginCatalogDrag(it,b,e);}catch{}});
   box.append(b);
  }
  if(lista.length>catLimite){const m=document.createElement('button');m.className='hce-bt cinza';m.style.gridColumn='1/-1';m.textContent='Mostrar mais ('+(lista.length-catLimite)+')';m.onclick=()=>{catLimite+=60;desenharItens();};box.append(m);}
  if(!lista.length)box.innerHTML='<div class="hce-vazio" style="grid-column:1/-1"><b>🔎</b>Nada com esse nome</div>';
 }

 /* ---------- botões do topo e da barra flutuante ---------- */
 const ZOOMS=['aerial','medium','close'];let zoomIdx=0;
 function ligar(topo,flut){
  topo.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;
   if(b.dataset.cam!=null){const E=ed();if(E.setCameraPreset)E.setCameraPreset(+b.dataset.cam);else document.querySelectorAll('.hc-preset-cameras button')[+b.dataset.cam]?.click();topo.querySelectorAll('[data-cam]').forEach(x=>x.classList.toggle('at',x===b));if(+b.dataset.cam===5)aviso('Câmera livre: W A S D andam, botão direito olha, R/F sobe e desce');return;}
   if(b.dataset.zoom){zoomIdx=Math.max(0,Math.min(2,zoomIdx+(b.dataset.zoom==='+'?1:-1)));clicar(`[data-zoom="${ZOOMS[zoomIdx]}"]`);return;}
   if(b.dataset.andar!=null){const E=ed(),atual=E.cF()?.name==='superior'?1:0;if(+b.dataset.andar!==atual){clicar('#hc-floor');setTimeout(()=>{marcarAndar();window.dispatchEvent(new Event('resize'));},400);}return;}
   const a=b.dataset.acao;if(a==='desfazer'){const E=ed();if(E.undoEdit)E.undoEdit();else clicar('[data-ed="undo"]');ultimo='';}else if(a==='salvar')salvar();else if(a==='baixar')baixar();else if(a==='abrir')abrirCopia();
  });
  flut.addEventListener('click',e=>{const b=e.target.closest('[data-f]');if(!b)return;acao(b.dataset.f);});
  document.addEventListener('keydown',e=>{const t=e.target;if(t&&/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))return;if(e.key==='Delete'&&ed()?.state?.sel){e.preventDefault();acao('apagar');}});
 }
 function marcarAndar(){const sup=ed()?.cF()?.name==='superior';document.querySelectorAll('#hce-andar button').forEach(b=>b.classList.toggle('at',(+b.dataset.andar===1)===sup));}
 function acao(f){const E=ed(),p=E.state.sel;if(!p)return;
  if(f==='girar')girar(45);
  else if(f==='copiar')E.copySel();
  else if(f==='travar')E.lockSel(!p.userLocked);
  else if(f==='apagar')E.deleteSel();
  else if(f==='trocar')window.hceEscolherObjeto?.(id=>trocarPor(p,id),'todos');
  ultimo='';}
 /* [v25] 🔁 Trocar por…: o objeto novo entra no mesmo lugar, virado para o mesmo lado; o antigo sai (Ctrl+Z volta) */
 function trocarPor(v,id){const E=ed(),F=E.cF();if(!v||!F||String(v.catalogId||v.catalog||'')===id)return;
  let p;try{p=E.addCatalog(F,id);}catch(e){aviso('⚠️ Não consegui trocar ('+(e.message||e)+')');return;}if(!p)return;
  p.dx=(v.cx+(v.dx||0))-(p.cx||0);p.dz=(v.cz+(v.dz||0))-(p.cz||0);p.dy=(v.y0+(v.dy||0))-(p.y0||0);p.rot=v.rot||0;if(v.tiltX)p.tiltX=v.tiltX;if(v.tiltZ)p.tiltZ=v.tiltZ;if(v.userLocked)p.userLocked=true;
  E.applyPiece(F,p);E.pushUndo(v);v.deleted=true;E.applyPiece(F,v);
  E.state.undo.push({created:[p],floor:E.floors.indexOf(F)});E.state.multi?.clear?.();E.state.sel=p;E.changed(p);ultimo='';
  aviso('🔁 Trocado. Ctrl+Z desfaz (duas vezes: tira o novo e devolve o antigo).',4000);}
 function girar(d){const E=ed(),p=E.state.sel;if(!p)return;const alvo=Math.round(p.rot*90)+d;
  if(E.setRotationDegrees){const antes=p.rot;E.setRotationDegrees(alvo);if(Math.abs(p.rot-antes)<1e-9&&!p.userLocked)aviso('Sem espaço para girar aqui. Afaste da parede ou ligue "Deixar encostar na parede".');}
  else{valor('#hc-rotation-degrees',alvo);clicar('[data-ed="rotation"]');}ultimo='';}

 /* ---------- painel do objeto escolhido (redesenha só quando muda) ---------- */
 let ultimo='',ultimaLista='';
 const dims=p=>[(p.b0[2]-p.b0[0])*(p.sx||1),(p.y1-p.y0)*(p.sy||1),(p.b0[3]-p.b0[1])*(p.sz||1)];
 function quadro(){
  try{const E=ed(),p=E?.state?.sel;
   const sig=p?[p.id,p.dx,p.dz,p.dy,p.rot,p.sx,p.sy,p.sz,p.userLocked,p.deleted,p.name].join('|'):'nada';
   const F=E?.cF(),sigL=F?F.name+'|'+F.pieces.length+'|'+F.pieces.filter(q=>q.deleted).length:'';
   if(sig!==ultimo||sigL!==ultimaLista){ultimo=sig;ultimaLista=sigL;painel();marcarAndar();}
   posicionarFlut(p);
  }catch(e){}
  requestAnimationFrame(quadro);
 }
 function posicionarFlut(p){const f=$('#hce-flut');if(!f)return;const E=ed();
  if(!p||p.deleted){f.hidden=true;return;}
  const r=root().querySelector('canvas')?.getBoundingClientRect();if(!r){f.hidden=true;return;}
  const q=E.project({x:p.cx+p.dx,y:p.y1+(p.dy||0),z:p.cz+p.dz}),x=r.left+q.x*r.width,y=r.top+q.y*r.height;
  if(x<r.left+20||x>r.right-20||y<r.top+40||y>r.bottom){f.hidden=true;return;}
  f.hidden=false;f.style.left=x+'px';f.style.top=y+'px';f.querySelector('[data-f="travar"]').textContent=p.userLocked?'🔓':'🔒';}
 function painel(){
  const E=ed(),p=E.state.sel,box=$('#hce-dir');if(!box)return;
  let h='';
  if(!p||p.deleted){h=`<div class="hce-tit">👆 Nenhum objeto escolhido</div><div class="hce-card"><div class="hce-vazio"><b>🪴</b>Clique num objeto do escritório para mexer nele,<br>ou arraste um do catálogo.</div></div>`;}
  else{
   const [w,a,d]=dims(p),y=p.y0+(p.dy||0),travado=!!p.userLocked||(p.locked&&!velho('#hc-edit-unlock')?.checked),giro=((Math.round(p.rot*90)%360)+360)%360;
   const barra=(id,rot,v,min,max,passo)=>`<div class="hce-campo"><label>${rot}<b id="${id}-v">${(+v).toFixed(2).replace('.',',')} m</b></label><input type="range" id="${id}" min="${min}" max="${max}" step="${passo}" value="${v}" ${travado?'disabled':''}></div>`;
   h=`<div class="hce-tit">${ICONE(p.name||'')} ${esc(p.name||(p.isWall?'Parede':'Peça'))} <span class="hce-sub" style="margin-left:auto">${p.isWall?'parede':p.isDoor?'porta':'objeto'}</span></div>
   ${travado?`<div class="hce-card" style="background:#fdf1d6;border-color:#f0dca6;font-weight:800;font-size:13px;color:#8d6410">🔒 ${p.userLocked?'Objeto travado. Toque em 🔓 para destravar.':'Mesa ou sofá usado pelos personagens. Para mexer, ligue "Liberar mesas e sofá" aqui embaixo.'}</div>`:''}
   <div class="hce-card"><div class="hce-campo"><label>🏷️ Nome <span class="hce-sub">snake_case · Enter grava</span></label><input class="hce-busca" id="hce-nome" value="${esc(p.name||'')}" maxlength="80" spellcheck="false" autocomplete="off"></div></div>
   <div class="hce-card">
    ${barra('hce-w','Largura',w,.05,Math.max(4,w*2),.01)}${barra('hce-d','Profundidade',d,.05,Math.max(4,d*2),.01)}${barra('hce-a','Altura',a,.05,Math.max(3,a*2),.01)}
    ${barra('hce-y','Altura do chão',y,0,3,.01)}
    <div class="hce-campo"><label>Girar<b>${giro}°</b></label><div class="hce-linha"><button class="hce-bt cinza" data-g="-45" ${travado?'disabled':''}>↺ 45°</button><button class="hce-bt cinza" data-g="45" ${travado?'disabled':''}>↻ 45°</button><button class="hce-bt cinza" data-g="90" ${travado?'disabled':''}>↻ 90°</button></div></div>
   </div>
   <div class="hce-linha"><button class="hce-bt cinza" data-p="copiar">⧉ Copiar</button><button class="hce-bt cinza" data-p="travar">${p.userLocked?'🔓 Destravar':'🔒 Travar'}</button><button class="hce-bt verm" data-p="apagar">🗑️ Apagar</button></div>`;
  }
  const opc=[['#hc-show-collisions','Mostrar barreiras dos personagens'],['#hc-show-gaps','Mostrar medidas das portas'],['#hc-allow-wall','Deixar encostar na parede'],['#hc-edit-unlock','Liberar mesas e sofá']];
  h+=`<div class="hce-card">${opc.map(([s,t])=>`<label class="hce-chk"><input type="checkbox" data-o="${s}" ${velho(s)?.checked?'checked':''}>${t}</label>`).join('')}</div>`;
  const F=E.cF(),pecas=(F?.pieces||[]).filter(q=>!q.deleted&&(q.name||q.catalogId));
  h+=`<div class="hce-tit">🗂️ No escritório <span class="hce-sub" style="margin-left:auto">${(F?.pieces||[]).filter(q=>!q.deleted).length} peças</span></div>
   <input class="hce-busca" id="hce-lbusca" placeholder="🔎 Achar no escritório…" value="${esc(listaBusca)}"><div class="hce-lista" id="hce-lista"></div>`;
  box.innerHTML=h;
  desenharLista(pecas,p);
  box.querySelectorAll('input[type=range]').forEach(inp=>{
   inp.oninput=()=>{const v=$('#'+inp.id+'-v');if(v)v.textContent=(+inp.value).toFixed(2).replace('.',',')+' m';};
   inp.onchange=()=>{const q=ed().state.sel;if(!q)return;
    if(inp.id==='hce-y'){valor('#hc-piece-y',(+inp.value).toFixed(2));ed().heightSel();}
    else{const [w,a,d]=dims(q),nw=inp.id==='hce-w'?+inp.value:w,na=inp.id==='hce-a'?+inp.value:a,nd=inp.id==='hce-d'?+inp.value:d;valor('#hc-size-x',nw.toFixed(3));valor('#hc-size-y',na.toFixed(3));valor('#hc-size-z',nd.toFixed(3));ed().sizeSel();}
    ultimo='';};});
  const nm=$('#hce-nome');
  if(nm){nm.oninput=()=>{const s=snake(nm.value);if(nm.value&&s!==nm.value&&/[A-Z\sÀ-ÿ-]/.test(nm.value)){const c=nm.selectionStart;nm.value=nm.value.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[\s-]+/g,'_').toLowerCase();try{nm.setSelectionRange(c,c);}catch{}}};
   const gravar=()=>{const q=ed().state.sel;if(!q)return;let novo=snake(nm.value);if(novo===q.name){nm.value=novo;return;}
    const livre=nomeLivre(novo,q);if(livre!==novo&&todasPecas().some(x=>x!==q&&x.name===novo)){aviso('Já existe '+novo+': usei '+livre);novo=livre;}
    valor('#hc-piece-name',novo);try{ed().renameSel();}catch{q.name=novo;}ultimo='';aviso('🏷️ Nome gravado: '+novo);};
   nm.onkeydown=e=>{e.stopPropagation();if(e.key==='Enter'){e.preventDefault();gravar();nm.blur();}if(e.key==='Escape'){nm.value=ed().state.sel?.name||'';nm.blur();}};
   nm.onchange=gravar;}
  box.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>girar(+b.dataset.g));
  box.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>acao(b.dataset.p));
  box.querySelectorAll('[data-o]').forEach(c=>c.onchange=()=>{marcar(c.dataset.o,c.checked);ultimo='';});
  const lb=$('#hce-lbusca');if(lb)lb.oninput=()=>{listaBusca=lb.value;desenharLista(pecas,ed().state.sel);};
 }
 let listaBusca='';
 function desenharLista(pecas,sel){const box=$('#hce-lista');if(!box)return;const t=listaBusca.trim().toLowerCase();
  const l=pecas.filter(q=>!t||(q.name||'').toLowerCase().includes(t)).slice(0,120);
  box.replaceChildren(...l.map(q=>{const b=document.createElement('button');b.textContent=ICONE(q.name||'')+' '+(q.name||'Objeto');if(q===sel)b.className='at';b.onclick=()=>{const E=ed();E.state.sel=q;E.state.multi.clear();try{E.updateStudioUi();}catch{}ultimo='';};return b;}));
  if(!l.length)box.innerHTML='<div class="hce-sub" style="padding:6px">Nenhum objeto com esse nome</div>';}

 /* ---------- salvar: banco da página (o Claude lê de lá) + cópia .json ---------- */
 async function banco(){try{return window.claude?.use?await claude.use('db'):null;}catch{return null;}}
 async function salvar(){
  const lay=ed().exportLayout(),db=await banco(),quando=new Date().toISOString();
  if(!db){aviso('💾 Sem conexão com o banco aqui: baixe o .json para não perder');return;}
  try{
   for(const [k,v] of Object.entries(lay.andares||{}))await db.doc('cenario/andar_'+k).set({dados:JSON.stringify(v),quando});
   await db.doc('cenario/npcs').set({dados:JSON.stringify(lay.npcs||[]),quando});
   await db.doc('cenario/rotas').set({dados:JSON.stringify(lay.rotas||{}),quando});
   await db.doc('cenario/meta').set({jogo:lay.jogo,versao:lay.versao,andares:Object.keys(lay.andares||{}),quando});
   aviso('✅ Cenário salvo. É só avisar o Claude que ele pega daqui.');
  }catch(e){aviso('⚠️ Não consegui salvar ('+(e?.code||e?.message||'erro')+'). Baixe o .json por segurança.');}
 }
 async function carregarDoBanco(){const db=await banco();if(!db)return;try{await window.hceCarregarGlb?.();montarCatalogo();}catch{}
  try{const meta=await db.doc('cenario/meta').get();if(!meta.exists)return;const m=meta.data();
   const lay={jogo:m.jogo,versao:m.versao,andares:{}};
   for(const k of m.andares||[]){const s=await db.doc('cenario/andar_'+k).get();if(s.exists)lay.andares[k]=JSON.parse(s.data().dados);}
   const n=await db.doc('cenario/npcs').get(),r=await db.doc('cenario/rotas').get();if(n.exists)lay.npcs=JSON.parse(n.data().dados);if(r.exists)lay.rotas=JSON.parse(r.data().dados);
   ed().importLayout(lay,true);ultimo='';aviso('📂 Abri o cenário salvo em '+new Date(m.quando).toLocaleString('pt-BR'));
  }catch(e){aviso('⚠️ Não consegui abrir o cenário salvo; fiquei com o do jogo.');}}
 /* cópia completa (30/11): cenário + equipe + vida + objetos (som, luz, movimento, .glb, juntados, mouses) + os sons enviados */
 async function copiaCompleta(){const db=await banco(),X=window.hceExtras?.()||null,sons={};
  if(db&&X)for(const s of X.sons||[])if(s.db&&s.partes){const p=[];try{for(let k=0;k<s.partes;k++){const d=await db.doc('sonsdados/'+s.id+'-'+k).get();p.push(d.exists?d.data().b64:'');}sons[s.id]=p;}catch{}}
  return {tipo:'hook_commit_editor',versao:1,quando:new Date().toISOString(),cenario:ed().exportLayout(),equipe:window.hceEquipeDados?.()||null,vida:window.hceVidaDados?.()||null,objetos:X,sonsdados:sons};}
 async function abrirCopia(){const inp=document.createElement('input');inp.type='file';inp.accept='.json,application/json';
  inp.onchange=async()=>{const f=inp.files?.[0];if(!f)return;let o;try{o=JSON.parse(await f.text());}catch{aviso('⚠️ Esse arquivo não é um .json válido');return;}await aplicarCopia(o);};
  inp.click();}
 async function aplicarCopia(o,semRecarregar){
   const lay=o?.tipo==='hook_commit_editor'?o.cenario:o;if(!lay?.andares){aviso('⚠️ Esse .json não é uma cópia do editor');return;}
   const db=await banco();
   if(o.tipo!=='hook_commit_editor'||!db){ed().importLayout(lay,true);ultimo='';aviso(o.tipo==='hook_commit_editor'?'📂 Cenário aberto. Equipe, vida e objetos só voltam no link do claude.ai.':'📂 Cenário aberto. Clique em 💾 Salvar para guardar.');return;}
   aviso('📂 Abrindo a cópia completa…');const quando=new Date().toISOString();
   try{for(const [k,v] of Object.entries(lay.andares||{}))await db.doc('cenario/andar_'+k).set({dados:JSON.stringify(v),quando});
    await db.doc('cenario/npcs').set({dados:JSON.stringify(lay.npcs||[]),quando});await db.doc('cenario/rotas').set({dados:JSON.stringify(lay.rotas||{}),quando});
    await db.doc('cenario/meta').set({jogo:lay.jogo,versao:lay.versao,andares:Object.keys(lay.andares||{}),quando});
    if(o.equipe)await db.doc('equipe/maos').set({dados:JSON.stringify(o.equipe),quando});
    if(o.vida)await db.doc('vida/ajustes').set({dados:JSON.stringify(o.vida),quando});
    if(o.objetos)await db.doc('objetos/extras').set({dados:JSON.stringify(o.objetos),quando});
    for(const [id,p] of Object.entries(o.sonsdados||{}))for(let k=0;k<p.length;k++)await db.doc('sonsdados/'+id+'-'+k).set({b64:p[k]});
    aviso('✅ Cópia completa aberta. Recarregando…');if(!semRecarregar)setTimeout(()=>location.reload(),900);
   }catch(e){aviso('⚠️ Não consegui abrir a cópia ('+(e?.code||e?.message||'erro')+')');}}
 window.hceCopia={copiaCompleta,abrirCopia,aplicarCopia};
 async function baixar(){
  const txt=JSON.stringify(await copiaCompleta()),nome='editor_hook_commit_completo_'+new Date().toISOString().slice(0,10)+'.json';
  try{const dl=window.claude?.use?await claude.use('downloads'):null;if(dl){await dl.save({filename:nome,data:txt});aviso('⬇ Cópia baixada: '+nome);return;}}catch{}
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:'application/json'}));a.download=nome;a.click();aviso('⬇ Cópia baixada: '+nome);
 }
})();
