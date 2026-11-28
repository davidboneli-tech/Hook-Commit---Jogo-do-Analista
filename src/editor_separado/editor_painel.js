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
  recolher();setInterval(recolher,1000);
  abas.onclick=e=>{const b=e.target.closest('[data-pg]');if(b)irPara(b.dataset.pg);};
  /* seções abrem e fecham e lembram como ficaram */
  const estado=lerLS('hce-secoes',{});
  doca.querySelectorAll('details.hc-editor-card').forEach(d=>{const k=chaveCard(d);if(k in estado)d.open=estado[k];d.addEventListener('toggle',()=>{const s=lerLS('hce-secoes',{});s[chaveCard(d)]=d.open;gravarLS('hce-secoes',s);});});
  cardPosicao();cardSom();cardLuz();cardMov();cardCargo();window.hceProntos?.card(novoCard);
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
  let ult='';setInterval(()=>{const s=document.getElementById('hc-npc-select'),nome=s?.value,n=ed()?.npcsLista?.().find(q=>q.name===nome);const box=$('#hce-mouse');if(!box)return;
   const tem=!!n?.mouseMesh,parado=!!extras.mouses?.[nome],sig=nome+tem+parado;if(sig===ult)return;ult=sig;
   box.innerHTML=!tem?'<div class="hce-sub">'+esc(nome||'Esta pessoa')+' não tem mouse que se mexe na mesa.</div>':`<label class="hce-chk2"><input type="checkbox" id="hce-mouse-on" ${parado?'':'checked'}> O mouse de ${esc(nome)} se mexe enquanto digita</label>`;
   const c=$('#hce-mouse-on');if(c)c.onchange=()=>{extras.mouses=extras.mouses||{};if(c.checked)delete extras.mouses[nome];else extras.mouses[nome]=true;root().hcMouseParado={...extras.mouses};ult='';};},600);}
 /* [1.4.0] chave de vistas por cargo: Hoje (júnior) · Pleno · Sênior. Muda o que aparece (peças com "Em que cargo aparece")
    e a sala do sênior (só na vista Sênior). Só muda a vista: o cenário salvo guarda tudo. */
 function chaveSenior(){const pil=[...document.querySelectorAll('.hce-topo .hce-pil')].find(p=>/sênior/i.test(p.textContent));if(!pil)return;
  pil.removeAttribute('title');pil.title='Como o escritório fica em cada cargo do jogador';
  pil.innerHTML='<button type="button" data-v="junior" title="Como o jogador júnior vê: sem a sala do sênior">🪑 Hoje</button><button type="button" data-v="pleno" title="Depois da promoção a pleno (ex.: a mesa em L)">📈 Pleno</button><button type="button" data-v="senior" class="at" title="Depois da promoção a sênior: com a sala do sênior">⭐ Sênior</button>';
  const salaSenior=mostrar=>{const E=ed(),F=E.floors[1],S=root().hcSalaSenior;if(!F?.pieces||!S)return 0;const ids=new Set(S.pecas().map(p=>String(p.id)));let n=0;
   for(const p of F.pieces){if(!ids.has(String(p.id)))continue;if(mostrar&&p.ocultoSenior){p.ocultoSenior=false;p.deleted=false;E.changed(p);n++;}else if(!mostrar&&!p.deleted&&!p.ocultoCargo){p.ocultoSenior=true;p.deleted=true;E.changed(p);n++;}}return n;};
  const NOMES={junior:'🪑 Hoje: como o jogador júnior vê o escritório.',pleno:'📈 Pleno: depois da primeira promoção.',senior:'⭐ Sênior: com a sala do sênior.'};
  const ir=(v,quieto)=>{const E=ed();if(!E)return;const antes=E.cF()?.name;
   const fim=()=>{salaSenior(v==='senior');try{root().hcCargo?.vista(v);}catch{}window.hceVistaCargo=v;pil.querySelectorAll('button').forEach(b=>b.classList.toggle('at',b.dataset.v===v));
    const n=(root().hcCargo?.lista?.()||[]).length;if(!quieto)aviso(NOMES[v]+(n?' ('+n+' peça'+(n>1?'s':'')+' com cargo marcado)':''));};
   if(v==='senior'&&antes!=='superior'){document.querySelector('#hce-andar [data-andar="1"]')?.click();setTimeout(fim,700);}else fim();};
  pil.querySelectorAll('button').forEach(b=>b.onclick=()=>ir(b.dataset.v));
  const espera=setInterval(()=>{if(root().hcCargo&&ed()?.floors?.[1]?.pieces){clearInterval(espera);ir('senior',true);}},800);}
 /* [1.4.0] cartão "Em que cargo aparece" (peças por cargo: ex.: a mesa do jogador só júnior, a mesa em L do pleno em diante) */
 function cardCargo(){const d=novoCard('hce-c-cargo','🏷️ Em que cargo aparece',`<div class="hce-cc-1" id="hce-cargo"></div>`);let ult='';
  setInterval(()=>{const box=$('#hce-cargo');if(!box)return;const p=sel(),C=root().hcCargo;const c=p&&C?C.de(p):'';const sig=(p?chaveP(p):'nada')+'|'+c+'|'+(window.hceVistaCargo||'');if(sig===ult)return;ult=sig;
   if(!p||!C){box.innerHTML='<div class="hce-sub">Escolha um objeto no escritório.</div>';return;}
   const OP=[['','Sempre (todos os cargos)'],['junior','Só júnior (some na promoção a pleno)'],['pleno','Do pleno em diante'],['senior','Só sênior']];
   box.innerHTML=`<select id="hce-cargo-q">${OP.map(([v,t])=>`<option value="${v}" ${v===c?'selected':''}>${t}</option>`).join('')}</select>
    <p class="hce-sub" style="margin:6px 0 0">Ex.: a mesa do júnior em "Só júnior" e a mesa em L em "Do pleno em diante". Use a chave <b>Hoje · Pleno · Sênior</b> no alto para ver cada cargo.</p>`;
   $('#hce-cargo-q').onchange=e=>{const v=e.target.value,E=ed();E.pushUndo?.(p);C.definir(p,v);E.changed(p);ult='';
    aviso(p.deleted?'🏷️ Marcado. Nesta vista ele fica escondido: troque para '+(v==='junior'?'Hoje':v==='pleno'?'Pleno':'Sênior')+' para ver.':'🏷️ '+(OP.find(o=>o[0]===v)?.[1]||'Sempre')+'.');};},500);}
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
 const PASSO={'hc-tilt-x':1,'hc-tilt-z':1,'hc-npc-angle':5,'hc-npc-x':.05,'hc-npc-z':.05};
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
  const TIPOS=[['','Parado (sem movimento)'],['mouse','🖱️ Mouse (vai e volta)'],['balanca','〰️ Balançar'],['gira','🔄 Girar devagar'],['pisca','✨ Piscar (tela, luz)'],['sobe','↕️ Subir e descer']];
  mov.innerHTML=`<select id="hce-mov-t">${TIPOS.map(([v,t])=>`<option value="${v}" ${(m.tipo||'')===v?'selected':''}>${t}</option>`).join('')}</select>
   ${m.tipo?`<label>Velocidade <b>${m.vel??1}×</b><input type="range" id="hce-mov-vel" min="0.25" max="3" step="0.25" value="${m.vel??1}"></label><label>Tamanho do movimento (cm)<input type="number" id="hce-mov-amp" min="0.5" max="50" step="0.5" value="${m.amp??3}" data-hce-aplica="movamp"></label>`:''}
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
   if(p){const f=(id,v)=>{const i=$(id);if(i&&document.activeElement!==i&&!i.closest('.hce-num:active'))i.value=(+v).toFixed(2);};f('#hce-pos-x',p.cx+p.dx);f('#hce-pos-z',p.cz+p.dz);f('#hce-pos-y',p.y0+(p.dy||0));}
   pintarExtras();pintarLuzes();
  }catch(e){}requestAnimationFrame(quadro);}

 /* ---------- 6. guardar no banco da página ---------- */
 async function banco(){try{return window.claude?.use?await claude.use('db'):null;}catch{return null;}}
 async function salvar(){const db=await banco();if(!db)return;try{await db.doc('objetos/extras').set({dados:JSON.stringify(extras),quando:new Date().toISOString()});}catch(e){aviso('⚠️ Som, luz e movimento não foram salvos ('+(e?.code||'erro')+')');}}
 async function carregar(){const db=await banco();if(!db||carregou)return;carregou=true;try{const s=await db.doc('objetos/extras').get();if(s.exists){const d=JSON.parse(s.data().dados||'{}');extras={...d,pecas:d.pecas||{},sons:d.sons||[],glb:d.glb||[],mouses:d.mouses||{},somAj:d.somAj||{},somVar:d.somVar||[]};root().hcMouseParado={...extras.mouses};}}catch{}}
 window.hceExtras=()=>extras;window.hceSalvarExtras=salvar;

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
  /* cor de cada material: baseColorFactor × média da textura (se houver) */
  const media=async ti=>{try{const im=json.images[json.textures[ti].source],bv=json.bufferViews[im.bufferView];const blob=new Blob([new Uint8Array(bin,bv.byteOffset||0,bv.byteLength)],{type:im.mimeType||'image/png'});
   const bmp=await createImageBitmap(blob);const c=document.createElement('canvas');c.width=c.height=16;const g=c.getContext('2d');g.drawImage(bmp,0,0,16,16);const px=g.getImageData(0,0,16,16).data;let r=0,gg=0,b=0;for(let k=0;k<px.length;k+=4){r+=px[k];gg+=px[k+1];b+=px[k+2];}const n=px.length/4;return [r/n/255,gg/n/255,b/n/255];}catch{return [1,1,1];}};
  const cores=[];for(const m of json.materials||[]){const pb=m.pbrMetallicRoughness||{},f=pb.baseColorFactor||[1,1,1,1];let c=[f[0],f[1],f[2]];if(pb.baseColorTexture){const t=await media(pb.baseColorTexture.index);c=c.map((x,i)=>x*t[i]);}cores.push(c.map(x=>Math.pow(Math.min(1,Math.max(0,x)),1/2.2)));}
  const mul=(a,b)=>{const o=new Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];o[i*4+j]=s;}return o;};
  const trs=n=>{if(n.matrix)return n.matrix;const [x,y,z,w]=n.rotation||[0,0,0,1],[sx,sy,sz]=n.scale||[1,1,1],[tx,ty,tz]=n.translation||[0,0,0];
   return [(1-2*(y*y+z*z))*sx,2*(x*y+z*w)*sx,2*(x*z-y*w)*sx,0,2*(x*y-z*w)*sy,(1-2*(x*x+z*z))*sy,2*(y*z+x*w)*sy,0,2*(x*z+y*w)*sz,2*(y*z-x*w)*sz,(1-2*(x*x+y*y))*sz,0,tx,ty,tz,1];};
  const tris=[];const visita=(ni,pai)=>{const n=json.nodes[ni],M=mul(pai,trs(n));
   if(n.mesh!=null)for(const pr of json.meshes[n.mesh].primitives){if(pr.mode!=null&&pr.mode!==4)continue;const P=acc(pr.attributes.POSITION),I=pr.indices!=null?acc(pr.indices):null,cor=cores[pr.material]||[.8,.8,.8];
    const V=k=>{const x=P[k*3],y=P[k*3+1],z=P[k*3+2];return [M[0]*x+M[4]*y+M[8]*z+M[12],M[1]*x+M[5]*y+M[9]*z+M[13],M[2]*x+M[6]*y+M[10]*z+M[14]];};
    const cnt=I?I.length:P.length/3;for(let k=0;k+2<cnt;k+=3)for(const q of [0,1,2])tris.push(...V(I?I[k+q]:k+q),...cor);}
   for(const c of n.children||[])visita(c,M);};
  const I4=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1];for(const r of (json.scenes?.[json.scene||0]?.nodes)||json.nodes.map((_,i)=>i))visita(r,I4);
  if(!tris.length)throw new Error('sem malha');
  let x0=1e9,y0=1e9,z0=1e9,x1=-1e9,y1=-1e9,z1=-1e9;for(let k=0;k<tris.length;k+=6){x0=Math.min(x0,tris[k]);x1=Math.max(x1,tris[k]);y0=Math.min(y0,tris[k+1]);y1=Math.max(y1,tris[k+1]);z0=Math.min(z0,tris[k+2]);z1=Math.max(z1,tris[k+2]);}
  let esc=1;const maior=Math.max(x1-x0,y1-y0,z1-z0);if(maior>50)esc=.01;else if(maior<.005)esc=100;   /* modelos em centímetros ou minúsculos */
  const cx=(x0+x1)/2,cz=(z0+z1)/2,base=new Float32Array(tris.length);for(let k=0;k<tris.length;k+=6){base[k]=(tris[k]-cx)*esc;base[k+1]=(tris[k+1]-y0)*esc;base[k+2]=(tris[k+2]-cz)*esc;base[k+3]=tris[k+3];base[k+4]=tris[k+4];base[k+5]=tris[k+5];}
  const nm=nome.replace(/\.glb$/i,'');return {id:'glb-'+nm.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9]+/g,'_').toLowerCase(),name:nm,sourceName:nm,pack:'Pasta .glb',category:'📁 Importados',size:[(x1-x0)*esc,(y1-y0)*esc,(z1-z0)*esc],base};}
 function entrarNoCatalogo(it){const E=ed();if(!E?.catalog)return false;const i=E.catalog.findIndex(c=>c.id===it.id);if(i>=0)E.catalog[i]=it;else E.catalog.push(it);return true;}
 async function abrirGlbs(files){const lista=[...files].filter(f=>/\.glb$/i.test(f.name));if(!lista.length){aviso('Nenhum arquivo .glb nessa pasta');return;}
  let assets=null;try{assets=window.claude?.use?await claude.use('assets'):null;}catch{}
  let ok=0;const falhas=[];for(const f of lista){try{aviso('📁 Lendo '+f.name+' ('+(ok+1)+' de '+lista.length+')…');const it=await lerGlb(await f.arrayBuffer(),f.name);entrarNoCatalogo(it);ok++;
    if(assets&&f.size<20*1024*1024){try{const r=await assets.upload(f);extras.glb=(extras.glb||[]).filter(g=>g.id!==it.id);extras.glb.push({id:it.id,nome:f.name,url:r.url});}catch{}}}
   catch(e){falhas.push(f.name+' ('+(e.message||'erro')+')');}}
  window.hceRecatalogo?.('📁 Importados');
  aviso('📁 '+ok+' modelo(s) no catálogo, em "📁 Importados".'+(falhas.length?' Não abriram: '+falhas.join(', '):'')+(assets?' Clique em 💾 Salvar para guardar.':' (Fora do claude.ai eles somem ao fechar.)'));}
 window.hceLerGlb=lerGlb;
 /* antes de abrir o cenário salvo, os .glb importados voltam para o catálogo (senão os objetos deles se perderiam) */
 window.hceCarregarGlb=async()=>{const db=await banco();if(!db)return;try{const s=await db.doc('objetos/extras').get();if(!s.exists)return;const d=JSON.parse(s.data().dados||'{}');
   for(const g of d.glb||[]){try{const r=await fetch(g.url);entrarNoCatalogo(await lerGlb(await r.arrayBuffer(),g.nome));}catch{}}}catch{}};
 function botaoGlb(){const b=[...document.querySelectorAll('.hce-esq .hce-bt.ouro')].find(x=>/glb/i.test(x.textContent));if(!b)return;b.disabled=false;b.title='Escolha uma pasta: todos os .glb dela entram no catálogo';
  const inp=document.createElement('input');inp.type='file';inp.multiple=true;inp.accept='.glb';inp.setAttribute('webkitdirectory','');inp.hidden=true;document.body.append(inp);
  b.onclick=()=>inp.click();inp.onchange=()=>{abrirGlbs(inp.files);inp.value='';};}

 /* ---------- 7. escolher QUALQUER objeto (mão do NPC, aba Vida): miniaturas, busca e ⭐ atalhos ---------- */
 let favs=lerLS('hce-favs',[]);
 window.hceFavoritos=()=>favs;
 window.hceEscolherObjeto=(fn)=>{const E=ed(),ap=o=>(window.hceApelidoCatalogo?.(o.id)||o.name||'').replace(/_/g,' ');
  const todos=(E.catalog||[]).filter(o=>!o.hiddenCatalog||Array.isArray(o.size)).sort((a,b)=>Math.max(...(a.size||[9]))-Math.max(...(b.size||[9])));
  const m=document.createElement('div');m.className='hce hce-modal';m.innerHTML=`<div class="hce-modal-box"><div class="hce-modal-topo"><b>✋ Escolha o objeto</b><input class="hce-busca" placeholder="🔎 Procurar (lata, papel, copo…)" id="hce-mo-b"><div class="hce-pil" id="hce-mo-f"><button data-f="peq" class="at">🧩 Pequenos</button><button data-f="fav">⭐ Atalhos</button><button data-f="todos">Todos</button></div><button class="hce-bt cinza" data-x>✕</button></div><div class="hce-modal-grade" id="hce-mo-g"></div><div class="hce-sub">Clique para escolher · ⭐ guarda como atalho</div></div>`;
  document.body.append(m);let filtro='peq',t='';const g=m.querySelector('#hce-mo-g');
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
