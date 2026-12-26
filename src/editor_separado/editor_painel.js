/* Editor separado do Hook & Commit — PACOTE de 27/11/2026 (pedido do David: "copie o editor antigo, não retire nada, melhore").
   O painel do editor antigo (.hc-edit, com todos os controles e eventos dele) fica encaixado na coluna da direita, com o visual novo:
   - Cenário: Objeto (girar e espelhar, tamanho e altura, duplicar e organizar, ocultos, ajustes avançados) + Cenário e câmera;
   - Equipe: posição do NPC (X, Y, Z, direção, aplicar, localizar, restaurar, ponto de conversa) e rotas (pontos, animação, espera...).
   Novidades: campo com setas ▲▼ em todo número (aplica sozinho), posição X/Y/Z do objeto, som, luz e movimento por objeto. */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),3400);};
 const lerLS=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d;}catch{return d;}};
 const gravarLS=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));}catch{}};
 let doca=null,modo='cenario',pagina='objects',extras={pecas:{},sons:[]},carregou=false;

 function esperar(){const R=root();if(!document.body.classList.contains('hce')||!ed()||!R?.querySelector('.hc-edit .hc-editor-tabs')){setTimeout(esperar,700);return;}montar();}
 setTimeout(esperar,1000);

 /* ---------- 1. o painel antigo vira a coluna da direita ---------- */
 function montar(){
  doca=root().querySelector('.hc-stage>.hc-edit')||root().querySelector('.hc-edit');if(!doca)return;
  doca.classList.add('hce-doca');
  const abas=document.createElement('div');abas.className='hce-doca-abas';
  abas.innerHTML='<button data-pg="objects" class="at">🧱 Objeto</button><button data-pg="layout">⚙️ Cenário e câmera</button>';
  const ws=doca.querySelector('.hc-editor-workspace');ws.before(abas);
  /* a camada "hcx" do editor antigo espalhava ferramentas pela tela (barra de cima, coluna da esquerda, rodapé):
     tudo volta para dentro do painel — câmera, encaixes, arquivos, recuperar, atalhos e ajuda em "Cenário e câmera";
     "Encontrar no cenário" no topo de "Objeto". Nada é apagado: os mesmos botões, com os mesmos eventos. */
  recolher();setInterval(()=>{recolher();limparObjeto();limparCenario();limparEquipe();},1000);
  abas.onclick=e=>{const b=e.target.closest('[data-pg]');if(b)irPara(b.dataset.pg);};
  /* seções abrem e fecham e lembram como ficaram */
  const estado=lerLS('hce-secoes',{});
  doca.querySelectorAll('details.hc-editor-card').forEach(d=>{const k=chaveCard(d);if(k in estado)d.open=estado[k];d.addEventListener('toggle',()=>{const s=lerLS('hce-secoes',{});s[chaveCard(d)]=d.open;gravarLS('hce-secoes',s);});});
  cardPosicao();cardGiro();cardSom();cardLuz();cardMov();cardCargo();window.hceProntos?.card(novoCard);limparObjeto();limparCenario();limparEquipe();
  melhorarNumeros(doca);new MutationObserver(()=>melhorarNumeros(doca)).observe(doca,{childList:true,subtree:true});
  /* nome em snake_case, como no resto do editor */
  const nm=doca.querySelector('#hc-piece-name');if(nm){nm.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'){e.preventDefault();doca.querySelector('[data-ed="rename"]')?.click();}});
   nm.addEventListener('input',()=>{const v=nm.value.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[\s-]+/g,'_').toLowerCase();if(v!==nm.value){const c=nm.selectionStart;nm.value=v;try{nm.setSelectionRange(c,c);}catch{}}});}
  window.addEventListener('hce-modo',e=>trocar(e.detail));
  document.querySelector('.hce-topo [data-acao="salvar"]')?.addEventListener('click',salvar);
  const camada=document.createElement('div');camada.className='hce hce-luzes';camada.id='hce-luzes';document.body.append(camada);
  carregar().finally(()=>requestAnimationFrame(quadro));
  chaveSenior();botaoGlb();cardMouse();
  trocar('cenario');
 }
 /* a camada hcx monta os menus dela depois (e às vezes de novo): de segundo em segundo, o que estiver fora volta para o painel */
 function recolher(){if(!doca)return;const pgObj=doca.querySelector('[data-editor-page="objects"]'),pgLay=doca.querySelector('[data-editor-page="layout"]');if(!pgObj||!pgLay)return;
  const fora=c=>!c.closest('.hc-editor-page');
  const seg=doca.querySelector('.hcx-seg');if(seg&&fora(seg)){seg.classList.add('hce-ferr');pgLay.prepend(seg);}
  doca.querySelectorAll('.hc-editor-card').forEach(c=>{if(!fora(c)||c.parentElement.closest('.hc-editor-card'))return;
   const alvo=c.querySelector('[data-route],#hc-npc-select')?doca.querySelector('[data-editor-page="npcs"]'):c.closest('.hcx-esquerda')?pgObj:pgLay;
   if(alvo===pgObj)pgObj.prepend(c);else alvo.append(c);
   if(c.tagName==='DETAILS'){const k=chaveCard(c),e=lerLS('hce-secoes',{});if(k in e)c.open=e[k];c.addEventListener('toggle',()=>{const s=lerLS('hce-secoes',{});s[chaveCard(c)]=c.open;gravarLS('hce-secoes',s);});}});
  for(const sel of ['.hcx-arq-exportar','.hcx-atalhos']){const x=doca.querySelector(sel);if(x&&fora(x)){x.classList.add('hc-editor-card','hce-solto');pgLay.append(x);}}
  melhorarNumeros(doca);}
 /* chave da sala do sênior (canto do 2º andar): "Sala de hoje" mostra como o jogador vê antes da promoção (sala vazia);
    "Sala do sênior" mostra os móveis dela para editar. Só muda a vista: o cenário salvo não guarda essas peças como apagadas. */
 /* 🖱️ mouse da mesa (Helena, Marcos...): se mexe ou fica parado — vale no editor e no jogo (próxima build) */
 function cardMouse(){const pg=doca.querySelector('[data-editor-page="npcs"]');if(!pg)return;const d=document.createElement('details');d.className='hc-editor-card hce-c-mouse';d.open=true;
  d.innerHTML='<summary>🖱️ Mouse da mesa</summary><div class="hc-card-controls hce-cc"><div class="hce-cc-1" id="hce-mouse"></div></div>';pg.append(d);
  const SEM_MOUSE=new Set(['Helena','Marcos','Sérgio']);   /* [04/12] o do Sérgio também saiu (pedido do David) */
  let ult='';setInterval(()=>{
   /* [04/12] o motor desta montagem ainda desenha o mouse embutido do Sérgio: esvazia a malha dele */
   for(const q of ed()?.npcsLista?.()||[])if(SEM_MOUSE.has(q.name)&&q.mouseBase?.length&&!root().hcMouseEmbutido){q.mouseBase=new Float32Array(0);q.mouseMesh=new Float32Array(0);}
   const s=document.getElementById('hc-npc-select'),nome=s?.value,n=ed()?.npcsLista?.().find(q=>q.name===nome);const box=$('#hce-mouse');if(!box)return;
   const tem=!!n?.mouseMesh,parado=!!extras.mouses?.[nome],sig=nome+tem+parado;if(sig===ult)return;ult=sig;
   /* [30/11] o mouse embutido (Helena, Marcos e, desde 04/12, Sérgio) saiu: o mouse da mesa agora é um objeto do catálogo, com posição livre */
   const saiu=tem&&SEM_MOUSE.has(nome);
   box.innerHTML=tem&&!saiu?`<label class="hce-chk2"><input type="checkbox" id="hce-mouse-on" ${parado?'':'checked'}> O mouse de ${esc(nome)} se mexe enquanto digita</label>`:'<div class="hce-sub">'+(saiu?'O mouse que vinha junto com '+esc(nome)+' saiu. ':'')+'Para pôr um mouse na mesa, arraste um <b>mouse_computador</b> do catálogo (à esquerda) e ajuste em 📐 Posição X · Y · Z e Girar.</div>';
   const c=$('#hce-mouse-on');if(c)c.onchange=()=>{extras.mouses=extras.mouses||{};if(c.checked)delete extras.mouses[nome];else extras.mouses[nome]=true;root().hcMouseParado={...extras.mouses};ult='';};},600);}
 /* [1.4.0] chave de vistas por cargo: Hoje (júnior) · Pleno · Sênior. Muda o que aparece (peças com "Em que cargo aparece")
    e a sala do sênior (só na vista Sênior). Só muda a vista: o cenário salvo guarda tudo. */
 function chaveSenior(){const pil=[...document.querySelectorAll('.hce-topo .hce-pil')].find(p=>/sênior/i.test(p.textContent));if(!pil)return;
  pil.removeAttribute('title');pil.title='Como o escritório fica em cada cargo do jogador';
  pil.innerHTML='<button type="button" data-v="junior" title="Como o jogador júnior vê: sem a sala do sênior">🪑 Hoje</button><button type="button" data-v="pleno" title="Depois da promoção a pleno (ex.: a mesa em L)">📈 Pleno</button><button type="button" data-v="senior" class="at" title="Depois da promoção a sênior: com a sala do sênior">⭐ Sênior</button>';
  const salaSenior=mostrar=>{const E=ed(),F=E.floors[1],S=root().hcSalaSenior;if(!F?.pieces||!S)return 0;const ids=new Set(S.pecas().map(p=>String(p.id)));let n=0;
   /* [v24] aplica no 2º andar (F), e não no andar que está na tela: E.changed(p) usava o andar atual e, aberto no térreo, quebrava ("reading 'splice'") ou estragava barreiras do térreo */
   for(const p of F.pieces){if(!ids.has(String(p.id)))continue;if(mostrar&&p.ocultoSenior){p.ocultoSenior=false;p.deleted=false;E.applyPiece(F,p);n++;}else if(!mostrar&&!p.deleted&&!p.ocultoCargo){p.ocultoSenior=true;p.deleted=true;E.applyPiece(F,p);n++;}}if(n)E.refreshGL(1);return n;};
  const NOMES={junior:'🪑 Hoje: como o jogador júnior vê o escritório.',pleno:'📈 Pleno: depois da primeira promoção.',senior:'⭐ Sênior: com a sala do sênior.'};
  const ir=(v,quieto)=>{const E=ed();if(!E)return;const antes=E.cF()?.name;
   const fim=()=>{salaSenior(v==='senior');try{root().hcCargo?.vista(v);}catch{}window.hceVistaCargo=v;pil.querySelectorAll('button').forEach(b=>b.classList.toggle('at',b.dataset.v===v));
    const n=(root().hcCargo?.lista?.()||[]).length;if(!quieto)aviso(NOMES[v]+(n?' ('+n+' peça'+(n>1?'s':'')+' com cargo marcado)':''));};
   if(v==='senior'&&antes!=='superior'){document.querySelector('#hce-andar [data-andar="1"]')?.click();setTimeout(fim,700);}else fim();};
  pil.querySelectorAll('button').forEach(b=>b.onclick=()=>ir(b.dataset.v));
  pil.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{try{localStorage.setItem('hce-vista-cargo',b.dataset.v);}catch{}}));
  /* [v21] abre na última vista usada (antes abria sempre no Sênior e confundia: David, 01/12) */
  let ultima='senior';try{ultima=localStorage.getItem('hce-vista-cargo')||'senior';}catch{}if(!NOMES[ultima])ultima='senior';
  const espera=setInterval(()=>{if(root().hcCargo&&ed()?.floors?.[1]?.pieces){clearInterval(espera);ir(ultima,true);}},800);}
 /* [1.4.0] cartão "Em que cargo aparece" (peças por cargo: ex.: a mesa do jogador só júnior, a mesa em L do pleno em diante) */
 function cardCargo(){const d=novoCard('hce-c-cargo','🏷️ Em que cargo aparece',`<div class="hce-cc-1" id="hce-cargo"></div>`);let ult='';const avisados=new Set();
  /* [v21] vale para a seleção inteira (grupo, várias peças com Shift ou arrastando um quadro) */
  const todas=()=>{const E=ed();if(!E)return [];const F=E.cF(),s=E.state;let L=[...(s.multi||[])];if(s.sel)L.push(s.sel);try{L=L.flatMap(p=>E.assemblyMembers(p,F));}catch{}return [...new Set(L)].filter(p=>p&&!p.isWall&&!p.isDoor);};
  const OP=[['','Sempre (todos os cargos)'],['junior','Só júnior (some na promoção a pleno)'],['ate_pleno','Até o pleno (some quando vira sênior)'],['pleno','Do pleno em diante'],['senior','Só sênior']];
  setInterval(()=>{const box=$('#hce-cargo');if(!box)return;const p=sel(),C=root().hcCargo,L=p&&C?todas():[];const cs=[...new Set(L.map(q=>C.de(q)))],c=cs.length===1?cs[0]:'*';
   const vista=window.hceVistaCargo||'senior';
   /* objeto novo colocado na vista Hoje ou Pleno sem cargo marcado: avisa uma vez */
   if(p&&C&&vista!=='senior'&&!C.de(p)&&(p.catalogId||p.sourceId)&&!avisados.has(p.id)){avisados.add(p.id);aviso('🏷️ Este objeto aparece em todos os cargos. Se ele é só da sala de hoje, escolha "Até o pleno" em 🏷️ Em que cargo aparece.',9000);}
   const sig=(p?L.map(chaveP).join(','):'nada')+'|'+cs.join(',')+'|'+vista;if(sig===ult)return;ult=sig;
   if(!p||!C){box.innerHTML='<div class="hce-sub">Escolha um objeto no escritório (ou vários: arraste um quadro ou use Shift).</div>';return;}
   box.innerHTML=`${L.length>1?`<div class="hce-sub" style="margin:0 0 6px"><b>${L.length} objetos selecionados</b>: a escolha vale para todos.</div>`:''}<select id="hce-cargo-q">${c==='*'?'<option value="*" selected>(cargos diferentes)</option>':''}${OP.map(([v,t])=>`<option value="${v}" ${v===c?'selected':''}>${t}</option>`).join('')}</select>
    <p class="hce-sub" style="margin:6px 0 0">Ex.: a bagunça da sala de hoje em "Até o pleno", a mesa em L em "Do pleno em diante" e os móveis da sala do sênior em "Só sênior". Use a chave <b>Hoje · Pleno · Sênior</b> no alto para conferir cada cargo.</p>`;
   $('#hce-cargo-q').onchange=e=>{const v=e.target.value;if(v==='*')return;const E=ed(),Ls=todas();for(const q of Ls){E.pushUndo?.(q);C.definir(q,v);E.changed(q);}ult='';
    const some=Ls.filter(q=>q.deleted).length,nome=OP.find(o=>o[0]===v)?.[1]||'Sempre';
    aviso('🏷️ '+(Ls.length>1?Ls.length+' objetos: ':'')+nome+'.'+(some?' Nesta vista '+(some>1?'eles ficam escondidos':'ele fica escondido')+': troque a chave Hoje · Pleno · Sênior para ver.':'')+' Clique em 💾 Salvar.');};},500);}
 const chaveCard=d=>[...d.classList].find(c=>/^hc-|^hce-/.test(c)&&c!=='hc-editor-card')||d.querySelector('summary')?.textContent||'';
 function irPara(pg){pagina=pg;const t=doca.querySelector(`[data-editor-tab="${pg}"]`);t?.click();doca.dataset.hcePg=pg;   /* a página visível é decidida pelo CSS (a camada hcx insistia em voltar para Objeto) */doca.querySelector('.hc-editor-workspace')?.scrollTo(0,0);doca.querySelectorAll('.hce-doca-abas [data-pg]').forEach(b=>b.classList.toggle('at',b.dataset.pg===pg));}
 function trocar(m){modo=m;if(!doca)return;
  document.body.classList.toggle('hce-doca-equipe',m==='equipe');
  if(m==='equipe'){irPara('npcs');const eq=$('#hce-eq-dir'),pg=doca.querySelector('[data-editor-page="npcs"]');
   if(eq&&pg&&eq.parentNode!==pg){eq.classList.remove('hce-dir');eq.classList.add('hce-eq-embed');pg.prepend(eq);}}
  else if(m==='cenario'){irPara(pagina==='npcs'?'objects':pagina);}
 }

 /* ---------- 2. número com setas ▲▼ (segure para repetir); muda e aplica sozinho ---------- */
 const APLICA={'hc-size-x':'[data-ed="size"]','hc-size-y':'[data-ed="size"]','hc-size-z':'[data-ed="size"]','hc-piece-y':'[data-ed="height"]','hc-tilt-x':'[data-ed="tilt"]','hc-tilt-z':'[data-ed="tilt"]',
  'hc-rotation-degrees':'[data-ed="rotation"]','hc-npc-x':'#hc-npc-apply','hc-npc-y':'#hc-npc-apply','hc-npc-z':'#hc-npc-apply','hc-npc-angle':'#hc-npc-apply'};
 const PASSO={'hce-giro-x':1,'hce-giro-y':1,'hce-giro-z':1,'hc-tilt-x':1,'hc-tilt-z':1,'hc-npc-angle':5,'hc-npc-x':.05,'hc-npc-z':.05};
 function aplicar(inp){if(inp.dataset.hceAplica){window['hceAplica_'+inp.dataset.hceAplica]?.(inp);return;}
  const sel=APLICA[inp.id]||(inp.dataset.route&&['x','z','espera','giro'].includes(inp.dataset.route)?'[data-route="apply"]':null);if(!sel)return;
  const b=doca.querySelector(sel)||document.querySelector(sel);if(b&&!b.disabled)b.click();}
 function melhorarNumeros(box){box.querySelectorAll('input[type=number]:not([data-hce-num])').forEach(inp=>{inp.dataset.hceNum='1';
  const w=document.createElement('span');w.className='hce-num';inp.before(w);
  const menos=document.createElement('button');menos.type='button';menos.className='hce-num-b';menos.textContent='−';menos.title='Diminuir';
  const mais=document.createElement('button');mais.type='button';mais.className='hce-num-b';mais.textContent='+';mais.title='Aumentar';
  w.append(menos,inp,mais);
  const passo=()=>PASSO[inp.id]||(+inp.step>0&&inp.step!=='any'?+inp.step:.01);
  const muda=d=>{let v=(+String(inp.value).replace(',','.')||0)+d*passo();if(inp.min!=='')v=Math.max(+inp.min,v);if(inp.max!=='')v=Math.min(+inp.max,v);const casas=(String(passo()).split('.')[1]||'').length;inp.value=v.toFixed(casas);inp.dispatchEvent(new Event('input',{bubbles:true}));};
  for(const [b,d] of [[menos,-1],[mais,1]]){let t=0,r=0;
   b.addEventListener('pointerdown',e=>{e.preventDefault();muda(d);t=setTimeout(()=>{r=setInterval(()=>muda(d),70);},420);});
   const fim=()=>{if(t||r){clearTimeout(t);clearInterval(r);t=r=0;aplicar(inp);}};b.addEventListener('pointerup',fim);b.addEventListener('pointerleave',fim);}
  inp.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'){e.preventDefault();aplicar(inp);inp.blur();}});
  inp.addEventListener('change',()=>aplicar(inp));});}

 /* 04/12 (v28, pedido do David): o painel do objeto sem controles repetidos. Nada é apagado, os botões só mudam de lugar ou ficam escondidos:
    - "Girar e espelhar" sai: o giro no chão é o Y do cartão Giro; os dois Espelhar e a dica das portas vão para o cartão Giro;
    - "Ajustes avançados" sai: a inclinação é o X e o Z do cartão Giro; "Restaurar objeto" vai para o cartão do objeto selecionado;
    - "Tamanho e altura" vira "Tamanho": a altura do chão é o Y do cartão Posição. */
 function limparObjeto(){if(!doca)return;const pg=doca.querySelector('[data-editor-page="objects"]');if(!pg)return;
  const esconde=n=>{if(n&&!n.hidden){n.hidden=true;n.style.display='none';}};
  const giro=pg.querySelector('.hce-c-giro .hce-cc');
  if(giro&&!giro.querySelector('.hce-espelhos')){const l=document.createElement('div');l.className='hce-espelhos';l.style.cssText='grid-column:1/-1;display:flex;gap:6px;flex-wrap:wrap';
   for(const k of ['mirror-x','mirror-z']){const b=pg.querySelector('[data-ed="'+k+'"]');if(b)l.append(b);}
   giro.append(l);const dica=pg.querySelector('.hc-rotation-card .hc-editor-lead');if(dica){dica.style.gridColumn='1/-1';dica.style.margin='0';giro.append(dica);}}
  esconde(pg.querySelector('.hc-rotation-card'));
  const rs=pg.querySelector('.hc-advanced-card [data-ed="reset"]'),cs=pg.querySelector('.hc-selected-card .hc-card-controls');if(rs&&cs)cs.append(rs);
  esconde(pg.querySelector('.hc-advanced-card'));
  const py=pg.querySelector('.hc-measures-card #hc-piece-y');esconde(py?py.closest('label')||py:null);esconde(pg.querySelector('.hc-measures-card [data-ed="height"]'));
  const tt=pg.querySelector('.hc-measures-card summary span');if(tt&&tt.textContent==='Tamanho e altura')tt.textContent='Tamanho';}
 /* 04/12 (v29, pedido do David): a aba "Cenário e câmera" mais curta. Nada é apagado: os mesmos botões e caixas, com os mesmos eventos.
    - "Arrastar câmera" sai (é o "Mover a vista" do topo);
    - Encaixes e proteção: dois grupos (Ver na tela / Liberar), nomes claros, chave liga/desliga e "🔓 liberado" no título;
    - Importar e Exportar juntos em "Cópia em arquivo"; "Como editar" e "Atalhos" juntos em "Atalhos e dicas";
    - "Objetos ocultos" vai para a aba Objeto; Recuperar ganha aviso; os cartões pouco usados ficam fechados no fim. */
 const CHAVES29=[['hc-show-gaps','Medidas das passagens','Mostra em metros a largura livre entre as paredes (portas e corredores).'],
  ['hc-show-collisions','Onde os personagens não passam','Pinta as barreiras que os NPCs e o jogador contornam.'],
  ['hc-allow-wall','Encostar nas paredes','Deixa o móvel encostar e entrar na parede.'],
  ['hc-edit-unlock','Mexer nas mesas e no sofá','Vêm travados porque os personagens sentam neles. O que você bloqueou continua bloqueado.']];
 function cssV29(){if(document.getElementById('hce-v29-css'))return;const s=document.createElement('style');s.id='hce-v29-css';const r='html body #hc-integrated .hc-edit ';
  s.textContent=r+'.hce-chaves{display:flex!important;flex-direction:column!important;gap:2px!important}'+
   r+'.hce-chaves label{display:flex!important;align-items:flex-start!important;gap:10px!important;padding:6px 0!important;margin:0!important;cursor:pointer!important;background:none!important;border:0!important}'+
   r+'.hce-chaves input[type=checkbox]{appearance:none!important;-webkit-appearance:none!important;flex:0 0 36px!important;width:36px!important;height:20px!important;min-height:0!important;margin:2px 0 0!important;padding:0!important;border:0!important;border-radius:10px!important;background:#D8D4C8!important;position:relative!important;cursor:pointer!important;transition:background .15s}'+
   r+'.hce-chaves input[type=checkbox]::before{content:"";position:absolute;top:2px;left:2px;width:16px;height:16px;border-radius:50%;background:#fff;box-shadow:0 1px 2px #0003;transition:left .15s}'+
   r+'.hce-chaves input[type=checkbox]:checked{background:#5E43A8!important}'+r+'.hce-chaves input[type=checkbox]:checked::before{left:18px}'+
   r+'.hce-ch-t b{display:block!important;font-size:14px!important;font-weight:600!important;color:#2E3358!important;line-height:1.3!important}'+
   r+'.hce-ch-t small{display:block!important;font-size:12px!important;font-weight:400!important;color:#7A7F94!important;line-height:1.35!important;margin-top:1px!important}'+
   r+'.hce-grupo{font-size:12px!important;font-weight:600!important;color:#7A7F94!important;letter-spacing:.03em!important;margin:8px 0 0!important}'+
   r+'.hce-libtag{margin-left:8px!important;font-size:12px!important;font-weight:600!important;padding:2px 8px!important;border-radius:8px!important;background:#FFF1D6!important;color:#8A5A00!important}'+
   r+'.hce-atalhos-dl{display:grid!important;grid-template-columns:auto 1fr!important;gap:6px 10px!important;margin:10px 0 0!important;align-items:center!important}'+
   r+'.hce-atalhos-dl>div{display:contents!important}'+r+'.hce-atalhos-dl :is(dt,dd){margin:0!important;font-size:13px!important;color:#4B5167!important}'+
   r+'.hce-aviso29{font-size:12px!important;color:#8E3B2A!important;margin:6px 0 0!important;line-height:1.35!important}';
  document.head.append(s);}
 function limparCenario(){if(!doca)return;const pgL=doca.querySelector('[data-editor-page="layout"]'),pgO=doca.querySelector('[data-editor-page="objects"]');if(!pgL||!pgO)return;cssV29();
  const esconde=n=>{if(n&&!n.hidden){n.hidden=true;n.style.display='none';}};
  esconde(doca.querySelector('.hc-camera-card [data-ed="pan"]'));
  /* Encaixes e proteção */
  const pr=doca.querySelector('.hc-protection-card'),prc=pr?.querySelector('.hc-card-controls');
  if(prc&&!prc.classList.contains('hce-chaves')){const lab=id=>{const i=doca.querySelector('#'+id);return i?i.closest('label'):null;};
   if(CHAVES29.every(([id])=>lab(id))){prc.classList.add('hce-chaves');const g=t=>{const d=document.createElement('div');d.className='hce-grupo';d.textContent=t;return d;};
    CHAVES29.forEach(([id,t,sub],k)=>{const l=lab(id),i=l.querySelector('input');[...l.childNodes].forEach(n=>{if(n!==i)n.remove();});
     const sp=document.createElement('span');sp.className='hce-ch-t';sp.innerHTML='<b></b><small></small>';sp.firstChild.textContent=t;sp.lastChild.textContent=sub;l.title='';l.append(sp);
     if(k===0)prc.append(g('👁️ Ver na tela'));if(k===2)prc.append(g('🔓 Liberar (só enquanto edita)'));prc.append(l);});}}
  if(pr){const sm=pr.querySelector('summary,h4');let tag=sm?.querySelector('.hce-libtag');const on=['hc-allow-wall','hc-edit-unlock'].some(id=>doca.querySelector('#'+id)?.checked);
   if(sm&&on&&!tag){tag=document.createElement('span');tag.className='hce-libtag';tag.textContent='🔓 liberado';sm.append(tag);}if(tag&&!on)tag.remove();}
  /* Cópia em arquivo: Exportar e Importar juntos */
  const fc=doca.querySelector('.hc-files-card'),fcc=fc?.querySelector('.hc-card-controls'),exp=doca.querySelector('[data-ed="export"]'),caixaExp=doca.querySelector('.hcx-arq-exportar');
  if(fcc&&exp&&caixaExp&&caixaExp.contains(exp)){fcc.prepend(exp);esconde(caixaExp.closest('.hce-solto')||caixaExp);}
  if(fc){const t=fc.querySelector(':scope>summary span,:scope>h4 span');if(t&&t.textContent!=='Cópia em arquivo')t.textContent='Cópia em arquivo';
   const p=fc.querySelector('.hc-editor-lead');const txt='O cenário fica guardado quando você clica em 💾 Salvar. Exporte só para ter uma cópia em arquivo.';if(p&&p.textContent!==txt)p.textContent=txt;}
  /* Atalhos e dicas: Como editar + Atalhos */
  const hc=doca.querySelector('.hc-help-card'),at=doca.querySelector('.hcx-atalhos'),dl=at?.querySelector('dl');
  if(hc&&dl){dl.classList.add('hce-atalhos-dl');hc.append(dl);esconde(at.closest('.hce-solto')||at);}
  if(hc){const t=hc.querySelector(':scope>summary span');if(t&&t.textContent!=='Atalhos e dicas')t.textContent='Atalhos e dicas';}
  /* Recuperar: aviso */
  const rc=doca.querySelector('.hc-recovery-card');if(rc&&!rc.querySelector('.hce-aviso29')){const p=document.createElement('p');p.className='hce-aviso29';p.textContent='⚠️ "Último cenário enviado" troca o cenário atual pelo que está no jogo. "Desfazer restauração" volta atrás.';rc.append(p);}
  /* Objetos ocultos vai para a aba Objeto */
  const oc=doca.querySelector('.hc-hidden-card');if(oc&&oc.closest('[data-editor-page]')!==pgO)pgO.append(oc);
  /* ordem da aba (uma vez): os pouco usados no fim, e fechados na primeira vez */
  if(!pgL.dataset.hce29){const aj=doca.querySelector('.hc-ajuda-card');if(fc&&rc&&hc&&aj){pgL.dataset.hce29='1';for(const c of [fc,rc,hc,aj])pgL.append(c);
   if(!lerLS('hce-v29',false)){for(const c of [rc,hc,aj])if(c.tagName==='DETAILS')c.open=false;gravarLS('hce-v29',true);}}}}
 /* 04/12 (v30, pedido do David): a aba Equipe mais curta. Nada é apagado: os mesmos campos e botões, com os mesmos eventos.
    - "Posição dos NPCs" vira "📍 Lugar de <pessoa>", com "Mudar lugar (clique no chão)" no topo; a caixa Personagem some (a escolha é a lista da Equipe);
    - "Sequência" vira "🚶 Trajeto de <pessoa>": sem a lista técnica de clipes, "Repetir rota" com chave, botões em Pontos e Testar;
    - textos velhos ("Exporte o layout"...) trocados; "Mouse da mesa" começa fechado. */
 function limparEquipe(){if(!doca)return;const pg=doca.querySelector('[data-editor-page="npcs"]');if(!pg)return;cssV29();
  const esconde=n=>{if(n&&!n.hidden){n.hidden=true;n.style.display='none';}};
  const nome=(window.hceEquipeNome?.()||'').trim(),de=nome?' de '+nome:'';
  pg.querySelectorAll(':scope>p.hc-editor-lead').forEach(p=>{if(/equipe do andar/i.test(p.textContent))esconde(p);});
  const fe=doca.querySelector('fieldset.hc-npc-editor:not(#hc-route-editor)');
  if(fe){const lg=fe.querySelector('legend'),t='📍 Lugar'+de;if(lg&&lg.textContent!==t)lg.textContent=t;
   const s=fe.querySelector('#hc-npc-select');esconde(s?s.closest('label')||s:null);
   let b=fe.querySelector('.hce-mudar-lugar');if(!b&&window.hceLugar){b=document.createElement('button');b.type='button';b.className='hce-mudar-lugar';b.style.gridColumn='1/-1';b.onclick=()=>window.hceLugar();(lg||fe.firstChild).after(b);}
   if(b){const at=!!window.hceLugarAtivo?.(),tx=at?'👆 Agora clique no chão…':'📍 Mudar lugar (clique no chão)';if(b.textContent!==tx)b.textContent=tx;b.style.background=at?'#F2D58E':'';}
   const sm=[...fe.querySelectorAll(':scope>small')].find(x=>!x.id),txt='Altura 0 = no chão. Os botões − e + valem na hora; se digitar o número, clique em Aplicar posição. Depois, 💾 Salvar.';if(sm&&sm.textContent!==txt)sm.textContent=txt;}
  const ui=doca.querySelector('#hc-route-editor');esconde(ui);   /* v34: o Trajeto só andava no editor, nunca no jogo; quem faz o NPC andar é a aba Vida (pedido do David, 05/12) */
  if(ui){const fix=()=>{const nm=(window.hceEquipeNome?.()||'').trim(),lg=ui.querySelector('legend'),t='🚶 Trajeto'+(nm?' de '+nm:'');if(lg&&lg.textContent!==t)lg.textContent=t;
    const nt=ui.querySelector('[data-route="notice"]');if(nt&&/Clips disponíveis/.test(nt.textContent)){const v=nt.textContent.replace(/^Clips disponíveis:[^.]*\.\s*/,'');if(v!==nt.textContent)nt.textContent=v;}};
   fix();if(!ui.dataset.hce30){ui.dataset.hce30='1';new MutationObserver(fix).observe(ui,{childList:true,subtree:true,characterData:true});
    const g=(t)=>{const d=document.createElement('div');d.className='hce-grupo';d.style.gridColumn='1/-1';d.textContent=t;return d;};
    const add=ui.querySelector('[data-route="add"]');if(add)add.before(g('📌 Pontos'));
    const lp=ui.querySelector('[data-route="loop"]'),ll=lp?.closest('label');
    if(lp&&ll){const w=document.createElement('div');w.className='hce-chaves';w.style.gridColumn='1/-1';[...ll.childNodes].forEach(n=>{if(n!==lp)n.remove();});
     const sp=document.createElement('span');sp.className='hce-ch-t';sp.innerHTML='<b>Repetir rota</b><small>Ao chegar no último ponto, volta para o primeiro.</small>';ll.append(sp);ll.before(w);w.append(ll);}
    const run=[...ui.querySelectorAll(':scope>button')].find(b=>/Executar sequência/.test(b.textContent));if(run)run.textContent='▶ Ver no jogo';
    const small=[...ui.querySelectorAll(':scope>small')].find(x=>!x.dataset.route);if(small){small.textContent='O trajeto procura passagem livre. Clique em 💾 Salvar para guardar o trajeto.';small.style.gridColumn='1/-1';}
    const ts=ui.querySelector('[data-route="test"]'),st=ui.querySelector('[data-route="stop"]');if(ts&&st){ui.append(g('▶️ Testar'));ts.textContent='Testar rota aqui';ui.append(ts,st);if(run)ui.append(run);if(small)ui.append(small);}}}
  const mc=pg.querySelector('.hce-c-mouse');if(mc&&!lerLS('hce-v30',false)){mc.open=false;gravarLS('hce-v30',true);}}
 /* ---------- 3. cartões novos no painel do objeto ---------- */
 function novoCard(classe,titulo,html,depois){const d=document.createElement('details');d.className='hc-editor-card '+classe;d.open=lerLS('hce-secoes',{})[classe]??true;
  d.innerHTML=`<summary>${titulo}</summary><div class="hc-card-controls hce-cc">${html}</div>`;
  d.addEventListener('toggle',()=>{const s=lerLS('hce-secoes',{});s[classe]=d.open;gravarLS('hce-secoes',s);});
  const pg=doca.querySelector('[data-editor-page="objects"]'),ref=depois&&pg.querySelector(depois);if(ref)ref.after(d);else pg.append(d);return d;}
 const sel=()=>{const p=ed()?.state?.sel;return p&&!p.deleted?p:null;};
 function cardPosicao(){novoCard('hce-c-pos','📐 Posição X · Y · Z',
  `<label>X (m) <span class="hce-sub">← →</span><input type="number" id="hce-pos-x" step="0.05" data-hce-aplica="xz"></label>
   <label>Z (m) <span class="hce-sub">↑ ↓</span><input type="number" id="hce-pos-z" step="0.05" data-hce-aplica="xz"></label>
   <label>Y · altura do chão (m)<input type="number" id="hce-pos-y" step="0.01" min="0" max="20" data-hce-aplica="y"></label>
   <p class="hce-sub" style="grid-column:1/-1;margin:0">Digite ou use − e +. Muda na hora (Ctrl+Z desfaz).</p>`,'.hc-selected-card');
  window.hceAplica_xz=()=>{const p=sel(),E=ed();if(!p)return;const x=+$('#hce-pos-x').value,z=+$('#hce-pos-z').value;if(!isFinite(x)||!isFinite(z))return;
   const b={dx:p.dx,dz:p.dz};E.pushUndo?.(p);if(E.tryMove(p,x-p.cx,z-p.cz)){E.changed(p);if(Math.abs(p.dx-(x-p.cx))>.01||Math.abs(p.dz-(z-p.cz))>.01)aviso('Encostou num limite (parede ou móvel): parou no ponto livre mais perto.');}
   else{E.state.undo.pop();aviso('Sem espaço ali (parede ou outro móvel). Ligue "Deixar encostar na parede" em Cenário e câmera, se precisar.');}};
  window.hceAplica_y=()=>{const v=$('#hce-pos-y').value,f=doca.querySelector('#hc-piece-y');if(!f)return;f.value=v;doca.querySelector('[data-ed="height"]')?.click();};}
 /* 30/11: giro nos três eixos. Y = giro no chão (o de sempre); X e Z = inclinação (a do "Ajustes avançados") */
 function cardGiro(){novoCard('hce-c-giro','🔄 Giro X · Y · Z',
  `<label>X (°) <span class="hce-sub">frente/trás</span><input type="number" id="hce-giro-x" step="1" min="-180" max="180" data-hce-aplica="giroxz"></label>
   <label>Y (°) <span class="hce-sub">no chão</span><input type="number" id="hce-giro-y" step="1" min="-360" max="360" data-hce-aplica="giroy"></label>
   <label>Z (°) <span class="hce-sub">para os lados</span><input type="number" id="hce-giro-z" step="1" min="-180" max="180" data-hce-aplica="giroxz"></label>
   <p class="hce-sub" style="grid-column:1/-1;margin:0">Digite ou use − e +. Ctrl+Z desfaz. Inclinar respeita paredes.</p>`,'.hce-c-pos');
  window.hceAplica_giroy=()=>{const E=ed(),p=sel();if(!p||!E)return;const v=Math.round(+String($('#hce-giro-y').value).replace(',','.'));if(!isFinite(v))return;E.setRotationDegrees(((v%360)+360)%360);};
  window.hceAplica_giroxz=()=>{const E=ed(),p=sel();if(!p||!E)return;if(p.isWall||p.isDoor){aviso('Paredes e portas não inclinam');return;}
   const x=document.querySelector('#hc-tilt-x'),z=document.querySelector('#hc-tilt-z');if(!x||!z)return;x.value=+String($('#hce-giro-x').value).replace(',','.')||0;z.value=+String($('#hce-giro-z').value).replace(',','.')||0;E.tiltSel();};}
 const SONS=[['','— sem som —'],['impressora','🖨️ Impressora imprimindo'],['xerox','🖨️ Xerox'],['fax','📠 Fax'],['clique2','🥫 Máquina (clique da lata)'],['bebedouro','💧 Bebedouro / água'],['torneira','🚰 Torneira'],['cafeteira','☕ Cafeteira'],['gole','☕ Gole'],['porta','🚪 Porta / gaveta'],['cadeira','🪑 Cadeira'],['celular','📱 Celular']];
 function cardSom(){novoCard('hce-c-som','🔊 Som do objeto',`<div class="hce-cc-1" id="hce-som"></div>`);}
 function cardLuz(){novoCard('hce-c-luz','💡 Luz do objeto',`<div class="hce-cc-1" id="hce-luz"></div>`);}
 function cardMov(){novoCard('hce-c-mov','🔁 Movimento do objeto',`<div class="hce-cc-1" id="hce-mov"></div>`);}
 const chaveP=p=>(ed().cF()?.name||'')+'|'+p.id;
 const ext=p=>extras.pecas[chaveP(p)]||{};
 function mudaExt(campo,v){const p=sel();if(!p)return;const k=chaveP(p),e=extras.pecas[k]=extras.pecas[k]||{};if(v==null)delete e[campo];else e[campo]={...(e[campo]||{}),...v};if(!Object.keys(e).length)delete extras.pecas[k];ultimoExt='';}
 let ultimoExt='';
 function pintarExtras(){const p=sel(),sig=p?chaveP(p)+JSON.stringify(ext(p))+(document.getElementById('hce-lz')?.hidden===false?'lz':'')+extras.sons.length+'|'+(extras.somVar||[]).length:'nada';if(sig===ultimoExt)return;ultimoExt=sig;
  const som=$('#hce-som'),luz=$('#hce-luz'),mov=$('#hce-mov');if(!som)return;
  if(!p){for(const b of [som,luz,mov])b.innerHTML='<div class="hce-sub">Escolha um objeto no escritório.</div>';return;}
  const e=ext(p),s=e.som||{},l=e.luz||{},m=e.mov||{};
  const ref=window.hceSom?.normal(s)||'';
  som.innerHTML=`<div class="hce-linha2"><select id="hce-som-q"><option value="">— sem som —</option>${window.hceSom?.opcoes(ref)||''}</select><button type="button" class="hce-play" id="hce-som-play" title="Ouvir">▶</button></div>
   <button type="button" class="hce-up" id="hce-som-est">🎚️ Editar o som (corte, tom, eco, volume…)</button>
   ${ref?`<label>Volume neste objeto <b>${Math.round((s.vol??.8)*100)}%</b><input type="range" id="hce-som-vol" min="0" max="100" value="${Math.round((s.vol??.8)*100)}"></label>
   <div class="hce-seg"><button type="button" data-q="uso" class="${s.quando!=='sempre'?'at':''}">Quando usam</button><button type="button" data-q="sempre" class="${s.quando==='sempre'?'at':''}">Sem parar</button></div>
   <label>Ouve-se até (m)<input type="number" id="hce-som-dist" min="1" max="30" step="1" value="${s.dist??6}" data-hce-aplica="somdist"></label>`:''}
   <button type="button" class="hce-up" id="hce-som-up">⬆️ Usar meu som (mp3 ou wav)</button><input type="file" id="hce-som-arq" accept="audio/*,.mp3,.wav,.ogg,.m4a" hidden>`;
  luz.innerHTML=`${window.hceLuz?.resumo(p)||''}<button type="button" class="hce-up hce-lz-abrir" id="hce-luz-est">💡 Abrir o estúdio de luz</button>`;
  const TIPOS=[['','Parado (sem movimento)'],['andar','🐭 Andar pela sala (bichinho)'],['mouse','🖱️ Mouse (vai e volta)'],['balanca','〰️ Balançar'],['gira','🔄 Girar devagar'],['pisca','✨ Piscar (tela, luz)'],['sobe','↕️ Subir e descer']];
  mov.innerHTML=`<select id="hce-mov-t">${TIPOS.map(([v,t])=>`<option value="${v}" ${(m.tipo||'')===v?'selected':''}>${t}</option>`).join('')}</select>
   ${m.tipo?`<label>Velocidade <b>${m.vel??1}×</b><input type="range" id="hce-mov-vel" min="0.25" max="3" step="0.25" value="${m.vel??1}"></label>`+(m.tipo==='andar'?`<label>Até onde ele passeia (raio em cm)<input type="number" id="hce-mov-amp" min="5" max="400" step="5" value="${m.amp??80}" data-hce-aplica="movamp"></label><button type="button" class="hce-up" id="hce-mov-frente">↻ Virar o focinho 90° <small>(se ele andar de lado ou de ré)</small></button><p class="hce-sub" style="margin:0">Ele passeia em volta de onde foi colocado e atravessa o que estiver no caminho: deixe um pedaço livre do chão. Selecionado, ele para no lugar para você mexer.</p>`:`<label>Tamanho do movimento (cm)<input type="number" id="hce-mov-amp" min="0.5" max="50" step="0.5" value="${m.amp??3}" data-hce-aplica="movamp"></label>`):''}
   <p class="hce-sub" style="margin:0">Os mouses da Helena e do Marcos: escolha "Parado" para tirar o movimento, ou "Mouse" para pôr.</p>`;
  melhorarNumeros(doca);ligarExtras();}
 function ligarExtras(){
  $('#hce-som-q').onchange=e=>{const v=e.target.value;if(!v)mudaExt('som',null);else{mudaExt('som',{ref:v,nome:null,url:null});window.hceSom?.tocar(v,{vol:ext(sel()).som?.vol??.8});}};
  $('#hce-som-play').onclick=()=>{const r=window.hceSom?.normal(ext(sel()).som);if(r)window.hceSom.tocar(r,{vol:ext(sel()).som?.vol??.8});else aviso('Escolha um som primeiro');};
  $('#hce-som-est').onclick=()=>window.hceSom?.abrir(window.hceSom.normal(ext(sel()).som)||'p:clique2',r=>{mudaExt('som',{ref:r,nome:null,url:null});ultimoExt='';});
  const vol=$('#hce-som-vol');if(vol)vol.onchange=()=>mudaExt('som',{vol:+vol.value/100});
  document.querySelectorAll('#hce-som [data-q]').forEach(b=>b.onclick=()=>mudaExt('som',{quando:b.dataset.q}));
  window.hceAplica_somdist=i=>mudaExt('som',{dist:+i.value});
  $('#hce-som-up').onclick=()=>$('#hce-som-arq').click();$('#hce-som-arq').onchange=enviarSom;
  $('#hce-luz-est').onclick=()=>window.hceLuz?.abrir(sel());
  $('#hce-mov-t').onchange=e=>{if(!e.target.value)mudaExt('mov',{tipo:'',parado:true});else mudaExt('mov',{tipo:e.target.value,parado:false});};
  const vl=$('#hce-mov-vel');if(vl)vl.onchange=()=>mudaExt('mov',{vel:+vl.value});
  const fr=$('#hce-mov-frente');if(fr)fr.onclick=()=>{mudaExt('mov',{frente:((ext(sel()).mov?.frente||0)+90)%360});aviso('🐭 Focinho virado: '+(ext(sel()).mov?.frente||0)+'°. Clique fora dele para ver andar.');};
  window.hceAplica_movamp=i=>mudaExt('mov',{amp:+i.value});}
 async function enviarSom(e){const f=e.target.files?.[0];e.target.value='';if(!f)return;
  if(f.size>40*1024*1024){aviso('⚠️ Arquivo grande demais (máximo 40 MB)');return;}
  const r=await window.hceSom?.enviar(f);if(r){mudaExt('som',{ref:r,nome:null,url:null,vol:.8});ultimoExt='';}}
 async function enviarSomAntigo(e){const f=e.target.files?.[0];e.target.value='';if(!f)return;
  if(f.size>15*1024*1024){aviso('⚠️ Arquivo grande demais (máximo 15 MB)');return;}
  let assets=null;try{assets=window.claude?.use?await claude.use('assets'):null;}catch{}
  if(!assets){aviso('⚠️ Aqui não dá para guardar arquivos. Abra o editor pelo link do claude.ai.');return;}
  try{aviso('⬆️ Enviando '+f.name+'…');const r=await assets.upload(f);const nome=f.name.replace(/\.[^.]+$/,'');extras.sons.push({nome,url:r.url,id:r.id});mudaExt('som',{url:r.url,nome:null,vol:.8});aviso('🎵 Som guardado: '+nome+'. Clique em 💾 Salvar.');}
  catch(err){aviso('⚠️ Não consegui enviar o som ('+(err?.code||err?.message||'erro')+')');}}

 /* ---------- 4. prévia das luzes (brilho por cima da cena) ---------- */
 function pintarLuzes(){const box=$('#hce-luzes');if(box&&window.hceLuz){box.innerHTML='';return;}   /* 28/11: a luz agora é de verdade (estúdio de luz) */
 if(!box)return;const E=ed(),F=E.cF();if(!F||modo==='vida'){box.innerHTML='';return;}
  const cv=root().querySelector('canvas'),r=cv.getBoundingClientRect(),vistos=new Set();
  for(const [k,e] of Object.entries(extras.pecas)){if(!e.luz?.on)continue;const [fn,id]=k.split('|');if(fn!==F.name)continue;const p=F.pieces.find(q=>String(q.id)===id);if(!p||p.deleted)continue;
   vistos.add(k);let el=box.querySelector(`[data-k="${CSS.escape(k)}"]`);if(!el){el=document.createElement('div');el.className='hce-luz';el.dataset.k=k;box.append(el);}
   const y=e.luz.alt??(p.y0+(p.y1-p.y0)*(p.sy||1)+(p.dy||0)),q=E.project({x:p.cx+p.dx,y,z:p.cz+p.dz}),q2=E.project({x:p.cx+p.dx+(e.luz.alcance??2.5),y,z:p.cz+p.dz});
   const raio=Math.max(14,Math.hypot((q2.x-q.x)*r.width,(q2.y-q.y)*r.height)),a=(e.luz.forca??60)/100;
   el.style.cssText=`left:${r.left+q.x*r.width}px;top:${r.top+q.y*r.height}px;width:${raio*2}px;height:${raio*2}px;background:radial-gradient(circle,${hexA(e.luz.cor||'#ffe7a8',.85*a)} 0%,${hexA(e.luz.cor||'#ffe7a8',.35*a)} 35%,transparent 70%)`;}
  box.querySelectorAll('.hce-luz').forEach(el=>{if(!vistos.has(el.dataset.k))el.remove();});}
 const hexA=(h,a)=>{const n=parseInt(h.slice(1),16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a.toFixed(2)})`;};

 /* ---------- 5. a cada quadro: campos X/Y/Z e extras do objeto escolhido ---------- */
 function quadro(){try{const p=sel();
   if(p){const f=(id,v)=>{const i=$(id);if(i&&document.activeElement!==i&&!i.closest('.hce-num:active'))i.value=(+v).toFixed(2);};f('#hce-pos-x',p.cx+p.dx);f('#hce-pos-z',p.cz+p.dz);f('#hce-pos-y',p.y0+(p.dy||0));
    const g=(id,v)=>{const i=$(id);if(i&&document.activeElement!==i&&!i.closest('.hce-num:active'))i.value=String(Math.round(v));};let gy=((p.rot||0)*90)%360;if(gy>180)gy-=360;g('#hce-giro-x',p.tiltX||0);g('#hce-giro-y',gy);g('#hce-giro-z',p.tiltZ||0);}
   pintarExtras();pintarLuzes();
  }catch(e){}requestAnimationFrame(quadro);}

 /* ---------- 6. guardar no banco da página ---------- */
 async function banco(){try{return window.claude?.use?await claude.use('db'):null;}catch{return null;}}
 async function salvar(){const db=await banco();if(!db)return;try{await db.doc('objetos/extras').set({dados:JSON.stringify(extras),quando:new Date().toISOString()});}catch(e){aviso('⚠️ Som, luz e movimento não foram salvos ('+(e?.code||'erro')+')');}}
 async function carregar(){const db=await banco();if(!db||carregou)return;carregou=true;try{const s=await db.doc('objetos/extras').get();if(s.exists){const d=JSON.parse(s.data().dados||'{}');extras={...d,pecas:d.pecas||{},sons:d.sons||[],glb:d.glb||[],mouses:d.mouses||{},somAj:d.somAj||{},somVar:d.somVar||[]};root().hcMouseParado={...extras.mouses};}}catch{}}
 window.hceExtras=()=>extras;window.hceSalvarExtras=salvar;
 /* [v22] objetos que andam: o motor lê globalThis.__hcAndantes (chave '<andar>|<id>', igual a extras.pecas) */
 setInterval(()=>{const A={};for(const [k,e] of Object.entries(extras.pecas||{}))if(e?.mov?.tipo==='andar'&&!e.mov.parado)A[k]={raio:(e.mov.amp??80)/100,vel:e.mov.vel??1,frente:e.mov.frente||0};globalThis.__hcAndantes=A;},400);

 /* [03/12] o banco de arquivos do editor on-line não aceita .glb: guardamos o .glb em base64 num arquivo de texto */
 window.hceGlbTexto=(buf,nome)=>{const u=new Uint8Array(buf);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return new File([btoa(s)],String(nome).replace(/\.glb$/i,'')+'.glb.txt',{type:'text/plain'});};
/* ---------- 8. 📁 Abrir pasta de .glb: cada modelo vira um objeto do catálogo (categoria "📁 Importados") ---------- */
 async function lerGlb(buf,nome){const dv=new DataView(buf);if(dv.getUint32(0,true)!==0x46546C67)throw new Error('não é .glb');
  let off=12,json=null,bin=null;while(off<buf.byteLength){const len=dv.getUint32(off,true),tipo=dv.getUint32(off+4,true),ini=off+8;
   if(tipo===0x4E4F534A)json=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,ini,len)));else if(tipo===0x004E4942)bin=buf.slice(ini,ini+len);off=ini+len;}
  if(!json)throw new Error('sem cena');
  const acc=i=>{const a=json.accessors[i],bv=json.bufferViews[a.bufferView],n={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16}[a.type],T={5126:Float32Array,5123:Uint16Array,5125:Uint32Array,5121:Uint8Array,5122:Int16Array,5120:Int8Array}[a.componentType];
   const st=bv.byteStride||0,o=(bv.byteOffset||0)+(a.byteOffset||0),out=new Float32Array(a.count*n);
   if((!st||st===n*T.BYTES_PER_ELEMENT)&&o%T.BYTES_PER_ELEMENT===0){const src=new T(bin,o,a.count*n);for(let k=0;k<out.length;k++)out[k]=src[k];}
   else{const d=new DataView(bin),passo=st||n*T.BYTES_PER_ELEMENT;for(let k=0;k<a.count;k++)for(let c=0;c<n;c++){const p=o+k*passo+c*T.BYTES_PER_ELEMENT;out[k*n+c]=T===Float32Array?d.getFloat32(p,true):T===Uint16Array?d.getUint16(p,true):T===Uint32Array?d.getUint32(p,true):T===Int16Array?d.getInt16(p,true):T===Int8Array?d.getInt8(p):d.getUint8(p);}}
   if(a.normalized&&T!==Float32Array){const m=T===Uint8Array?255:T===Uint16Array?65535:T===Int16Array?32767:127;for(let k=0;k<out.length;k++)out[k]/=m;}return out;};
  /* [v20] textura de verdade: a cor de cada vértice vem da imagem (TEXCOORD_0), e não mais da média.
     Modelos de IA (Tripo etc.) têm a porta, o puxador e o veio só pintados na textura (David, 01/12). */
  const lin=x=>Math.pow(Math.min(1,Math.max(0,x)),1/2.2);
  const imagem=async ti=>{try{const im=json.images[json.textures[ti].source],bv=json.bufferViews[im.bufferView];const blob=new Blob([new Uint8Array(bin,bv.byteOffset||0,bv.byteLength)],{type:im.mimeType||'image/png'});
   const bmp=await createImageBitmap(blob);const S=256,c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(bmp,0,0,S,S);return {S,px:g.getImageData(0,0,S,S).data};}catch{return null;}};
  /* amostra com filtro bilinear e repetição (glTF: u,v com origem no canto de cima) */
  const amostra=(T,u,v)=>{const S=T.S,x=((u%1)+1)%1*S-.5,y=((v%1)+1)%1*S-.5,x0=Math.floor(x),y0=Math.floor(y),fx=x-x0,fy=y-y0,o=[0,0,0];
   for(const[dx,dy,w]of[[0,0,(1-fx)*(1-fy)],[1,0,fx*(1-fy)],[0,1,(1-fx)*fy],[1,1,fx*fy]]){const xx=((x0+dx)%S+S)%S,yy=((y0+dy)%S+S)%S,k=(yy*S+xx)*4;o[0]+=T.px[k]*w;o[1]+=T.px[k+1]*w;o[2]+=T.px[k+2]*w;}return [o[0]/255,o[1]/255,o[2]/255];};
  const mats=[];for(const m of json.materials||[]){const pb=m.pbrMetallicRoughness||{},f=pb.baseColorFactor||[1,1,1,1];
   mats.push({f:[lin(f[0]),lin(f[1]),lin(f[2])],T:pb.baseColorTexture?await imagem(pb.baseColorTexture.index):null});}
  const mul=(a,b)=>{const o=new Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];o[i*4+j]=s;}return o;};
  const trs=n=>{if(n.matrix)return n.matrix;const [x,y,z,w]=n.rotation||[0,0,0,1],[sx,sy,sz]=n.scale||[1,1,1],[tx,ty,tz]=n.translation||[0,0,0];
   return [(1-2*(y*y+z*z))*sx,2*(x*y+z*w)*sx,2*(x*z-y*w)*sx,0,2*(x*y-z*w)*sy,(1-2*(x*x+z*z))*sy,2*(y*z+x*w)*sy,0,2*(x*z+y*w)*sz,2*(y*z-x*w)*sz,(1-2*(x*x+y*y))*sz,0,tx,ty,tz,1];};
  /* sombreado assado na cor (o motor não calcula luz por face): topo claro, frente média, lados e fundo mais escuros */
  const LZ=(()=>{const v=[.35,1,.55],n=Math.hypot(...v);return v.map(x=>x/n);})();
  const assado=/Hook & Commit/.test(json.asset?.generator||'');   /* peça juntada: a sombra já vem na cor */
  const sombra=(a,b,c)=>{if(assado)return 1;const u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],w=[c[0]-a[0],c[1]-a[1],c[2]-a[2]],n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],l=Math.hypot(...n)||1;
   const d=(n[0]*LZ[0]+n[1]*LZ[1]+n[2]*LZ[2])/l;return .66+.34*Math.max(0,d)+.06*Math.min(0,d);};
  const tris=[],pares=[];let anim=null;const visita=(ni,pai)=>{const n=json.nodes[ni],M=mul(pai,trs(n));
   if(n.mesh!=null)for(const pr of json.meshes[n.mesh].primitives){if(pr.mode!=null&&pr.mode!==4)continue;const P=acc(pr.attributes.POSITION),I=pr.indices!=null?acc(pr.indices):null,mt=mats[pr.material]||{f:[.8,.8,.8],T:null};
    const UV=mt.T&&pr.attributes.TEXCOORD_0!=null?acc(pr.attributes.TEXCOORD_0):null;
    const CO=pr.attributes.COLOR_0!=null?acc(pr.attributes.COLOR_0):null,nc=CO?json.accessors[pr.attributes.COLOR_0].type==='VEC4'?4:3:0;
    const V=k=>{const x=P[k*3],y=P[k*3+1],z=P[k*3+2];return [M[0]*x+M[4]*y+M[8]*z+M[12],M[1]*x+M[5]*y+M[9]*z+M[13],M[2]*x+M[6]*y+M[10]*z+M[14]];};
    const cor=(uv,s)=>{const c=UV?amostra(mt.T,uv[0],uv[1]):(mt.T?[.8,.8,.8]:[1,1,1]);return [c[0]*mt.f[0]*s,c[1]*mt.f[1]*s,c[2]*mt.f[2]*s];};
    const corV=(i,s)=>[0,1,2].map(j=>lin(CO[i*nc+j])*mt.f[j]*s);
    /* [v23] quadros de animação (extras.hcQuadros): cada canto guarda de qual(is) vértice(s) veio, para mexer junto */
    const hq=json.meshes[n.mesh].extras?.hcQuadros;if(hq&&!anim)anim={...hq,M,ini:tris.length/6};const usa=!!hq&&anim?.M===M;
    const emite=(a,b,c,ua,ub,uc,s,pa,pb,pc)=>{tris.push(...a,...cor(ua,s),...b,...cor(ub,s),...c,...cor(uc,s));if(usa)pares.push(...pa,...pb,...pc);};
    const meio=(p,q)=>[(p[0]+q[0])/2,(p[1]+q[1])/2,(p[2]+q[2])/2],meio2=(p,q)=>[(p[0]+q[0])/2,(p[1]+q[1])/2];
    const cnt=I?I.length:P.length/3;for(let k=0;k+2<cnt;k+=3){const ia=I?I[k]:k,ib=I?I[k+1]:k+1,ic=I?I[k+2]:k+2,a=V(ia),b=V(ib),c=V(ic),s=sombra(a,b,c);
     if(CO&&!UV){tris.push(...a,...corV(ia,s),...b,...corV(ib,s),...c,...corV(ic,s));continue;}
     const qa=[ia,ia],qb=[ib,ib],qc=[ic,ic];
     if(!UV){emite(a,b,c,null,null,null,s,qa,qb,qc);continue;}
     const ua=[UV[ia*2],UV[ia*2+1]],ub=[UV[ib*2],UV[ib*2+1]],uc=[UV[ic*2],UV[ic*2+1]];
     /* triângulo grande na textura: divide em 4 para o desenho (porta, friso) não sumir */
     const px=Math.max(Math.hypot(ub[0]-ua[0],ub[1]-ua[1]),Math.hypot(uc[0]-ub[0],uc[1]-ub[1]),Math.hypot(ua[0]-uc[0],ua[1]-uc[1]))*mt.T.S;
     if(px>4&&px<200){const ab=meio(a,b),bc=meio(b,c),ca=meio(c,a),uab=meio2(ua,ub),ubc=meio2(ub,uc),uca=meio2(uc,ua);
      const qab=[ia,ib],qbc=[ib,ic],qca=[ic,ia];
      emite(a,ab,ca,ua,uab,uca,s,qa,qab,qca);emite(ab,b,bc,uab,ub,ubc,s,qab,qb,qbc);emite(ca,bc,c,uca,ubc,uc,s,qca,qbc,qc);emite(ab,bc,ca,uab,ubc,uca,s,qab,qbc,qca);}
     else emite(a,b,c,ua,ub,uc,s,qa,qb,qc);}}
   for(const c of n.children||[])visita(c,M);};
  const I4=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1];for(const r of (json.scenes?.[json.scene||0]?.nodes)||json.nodes.map((_,i)=>i))visita(r,I4);
  if(!tris.length)throw new Error('sem malha');
  let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9;for(let k=0;k<tris.length;k+=6){x0=Math.min(x0,tris[k]);x1=Math.max(x1,tris[k]);y0=Math.min(y0,tris[k+1]);y1=Math.max(y1,tris[k+1]);z0=Math.min(z0,tris[k+2]);z1=Math.max(z1,tris[k+2]);}
  let esc=1;const maior=Math.max(x1-x0,y1-y0,z1-z0);if(maior>50)esc=.01;else if(maior<.005)esc=100;   /* modelos em centímetros ou minúsculos */
  const cx=(x0+x1)/2,cz=(z0+z1)/2,base=new Float32Array(tris.length);for(let k=0;k<tris.length;k+=6){base[k]=(tris[k]-cx)*esc;base[k+1]=(tris[k+1]-y0)*esc;base[k+2]=(tris[k+2]-cz)*esc;base[k+3]=tris[k+3];base[k+4]=tris[k+4];base[k+5]=tris[k+5];}
  let quadros=null;if(anim&&pares.length===tris.length/3&&anim.ini===0){const bv=json.bufferViews[anim.bufferView];quadros={n:anim.n,fps:anim.fps||12,verts:anim.verts,F:new Float32Array(bin.slice((bv.byteOffset||0),(bv.byteOffset||0)+bv.byteLength)),pares:new Uint32Array(pares),M:anim.M,cx,y0,cz,esc,uso:anim.uso||'parado'};}
  const nm=nome.replace(/\.glb$/i,'');return {quadros,id:'glb-'+nm.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9]+/g,'_').toLowerCase(),name:nm,sourceName:nm,pack:'Pasta .glb',category:'📁 Importados',size:[(x1-x0)*esc,(y1-y0)*esc,(z1-z0)*esc],base};}
 function entrarNoCatalogo(it){const E=ed();if(!E?.catalog)return false;const i=E.catalog.findIndex(c=>c.id===it.id);if(i>=0)E.catalog[i]=it;else E.catalog.push(it);return true;}
 /* [v25] a categoria vem do nome da pasta onde o .glb está (ex.: "Cadeiras/cadeira_azul.glb" → "📁 Cadeiras") */
 function catPasta(f){const r=String(f.webkitRelativePath||'').split('/').filter(Boolean);if(r.length<2)return null;const n=r[r.length-2].replace(/[_-]+/g,' ').trim();return n?'📁 '+n.charAt(0).toUpperCase()+n.slice(1):null;}
 async function abrirGlbs(files){const lista=[...files].filter(f=>/\.glb$/i.test(f.name));if(!lista.length){aviso('Nenhum arquivo .glb nessa pasta');return;}
  let assets=null;try{assets=window.claude?.use?await claude.use('assets'):null;}catch{}
  let ok=0;const falhas=[],cats=new Set();for(const f of lista){try{aviso('📁 Lendo '+f.name+' ('+(ok+1)+' de '+lista.length+')…');const it=await lerGlb(await f.arrayBuffer(),f.name);const cat=catPasta(f);if(cat)it.category=cat;cats.add(it.category);entrarNoCatalogo(it);ok++;
    if(assets&&f.size<14*1024*1024){try{const r=await assets.upload(window.hceGlbTexto(await f.arrayBuffer(),f.name));extras.glb=(extras.glb||[]).filter(g=>g.id!==it.id);extras.glb.push({id:it.id,nome:f.name,url:r.url,cat:it.category,b64:true});}catch(e){aviso('⚠️ Não consegui guardar '+f.name+' no editor on-line: ele some ao reabrir. Avise o Claude.');}}}   /* [03/12] o banco não aceita .glb: vai como texto (base64) */
   catch(e){falhas.push(f.name+' ('+(e.message||'erro')+')');}}
  const c1=cats.size===1?[...cats][0]:null;window.hceRecatalogo?.(c1||'Todos');
  aviso('📁 '+ok+' modelo(s) no catálogo, em '+[...cats].map(c=>'"'+c+'"').join(', ')+'.'+(falhas.length?' Não abriram: '+falhas.join(', '):'')+(assets?' Clique em 💾 Salvar para guardar.':' (Fora do claude.ai eles somem ao fechar.)'));}
 window.hceLerGlb=lerGlb;
 /* antes de abrir o cenário salvo, os .glb importados voltam para o catálogo (senão os objetos deles se perderiam) */
 window.hceCarregarGlb=async()=>{const db=await banco();if(!db)return;try{const s=await db.doc('objetos/extras').get();if(!s.exists)return;const d=JSON.parse(s.data().dados||'{}');
   for(const g of d.glb||[]){try{const r=await fetch(g.url);let ab=await r.arrayBuffer();if(g.b64)ab=Uint8Array.from(atob(new TextDecoder().decode(ab)),c=>c.charCodeAt(0)).buffer;const it=await lerGlb(ab,g.nome);if(g.cat)it.category=g.cat;entrarNoCatalogo(it);}catch{}}}catch{}};
 function botaoGlb(){const b=[...document.querySelectorAll('.hce-esq .hce-bt.ouro')].find(x=>/glb/i.test(x.textContent));if(!b)return;b.disabled=false;b.title='Escolha uma pasta: todos os .glb dela entram no catálogo';
  const inp=document.createElement('input');inp.type='file';inp.multiple=true;inp.accept='.glb';inp.setAttribute('webkitdirectory','');inp.hidden=true;document.body.append(inp);
  b.onclick=()=>inp.click();inp.onchange=()=>{abrirGlbs(inp.files);inp.value='';};}

 /* ---------- 7. escolher QUALQUER objeto (mão do NPC, aba Vida): miniaturas, busca e ⭐ atalhos ---------- */
 let favs=lerLS('hce-favs',[]);
 window.hceFavoritos=()=>favs;
 window.hceEscolherObjeto=(fn,inicio)=>{const E=ed(),ap=o=>(window.hceApelidoCatalogo?.(o.id)||o.name||'').replace(/_/g,' ');
  const todos=(E.catalog||[]).filter(o=>!o.hiddenCatalog||Array.isArray(o.size)).sort((a,b)=>Math.max(...(a.size||[9]))-Math.max(...(b.size||[9])));
  const m=document.createElement('div');m.className='hce hce-modal';m.innerHTML=`<div class="hce-modal-box"><div class="hce-modal-topo"><b>✋ Escolha o objeto</b><input class="hce-busca" placeholder="🔎 Procurar (lata, papel, copo…)" id="hce-mo-b"><div class="hce-pil" id="hce-mo-f"><button data-f="peq" class="at">🧩 Pequenos</button><button data-f="fav">⭐ Atalhos</button><button data-f="todos">Todos</button></div><button class="hce-bt cinza" data-x>✕</button></div><div class="hce-modal-grade" id="hce-mo-g"></div><div class="hce-sub">Clique para escolher · ⭐ guarda como atalho</div></div>`;
  document.body.append(m);let filtro=inicio||'peq',t='';if(inicio)m.querySelectorAll('[data-f]').forEach(x=>x.classList.toggle('at',x.dataset.f===inicio));const g=m.querySelector('#hce-mo-g');
  const pinta=()=>{const l=todos.filter(o=>(filtro==='todos'||(filtro==='fav'?favs.includes(o.id):Math.max(...(o.size||[9]))<.6))&&(!t||(ap(o)+' '+o.name).toLowerCase().includes(t))).slice(0,120);
   g.replaceChildren(...l.map(o=>{const b=document.createElement('div');b.className='hce-it';b.title=ap(o)+(o.size?' · '+o.size.map(n=>(+n).toFixed(2)).join(' × ')+' m':'');
    if(E.thumb){const c=document.createElement('canvas');try{E.thumb(c,o);}catch{}b.append(c);}const n=document.createElement('span');n.textContent=ap(o);b.append(n);
    const st=document.createElement('i');st.className='hce-estrela'+(favs.includes(o.id)?' on':'');st.textContent='⭐';st.onclick=e=>{e.stopPropagation();favs=favs.includes(o.id)?favs.filter(x=>x!==o.id):[...favs,o.id];gravarLS('hce-favs',favs);st.classList.toggle('on');};b.append(st);
    b.onclick=()=>{m.remove();fn(o.id);};return b;}));
   if(!l.length)g.innerHTML='<div class="hce-vazio">Nada com esse nome aqui. Tente "Todos".</div>';};
  m.querySelector('#hce-mo-b').oninput=e=>{t=e.target.value.trim().toLowerCase();pinta();};m.querySelector('#hce-mo-b').onkeydown=e=>e.stopPropagation();
  m.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{filtro=b.dataset.f;m.querySelectorAll('[data-f]').forEach(x=>x.classList.toggle('at',x===b));pinta();});
  m.querySelector('[data-x]').onclick=()=>m.remove();m.onclick=e=>{if(e.target===m)m.remove();};pinta();setTimeout(()=>m.querySelector('#hce-mo-b').focus(),50);};
})();
