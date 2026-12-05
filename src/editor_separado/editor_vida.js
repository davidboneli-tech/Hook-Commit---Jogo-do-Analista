/* Editor separado do Hook & Commit — parte 3a: VIDA (esboço 2 aprovado pelo David em 27/11/2026).
   Lugares no mapa (pinos que se arrastam, seta que gira), para onde cada pessoa vai (bolinhas = quantas vezes),
   rotina em passos no lugar (ex.: abrir gaveta → procurar → fechar) e teste "só ela" / "com todos".
   Motor: vida_motor.py (root.hceVida). Guardado no banco da página: doc vida/ajustes. */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const V=()=>root()?.hceVida;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),3400);};
 const ID={Helena:'helena',Marcos:'marcos','Patrícia':'patricia',Renata:'renata','Sérgio':'sergio',Arnaldo:'arnaldo',Eduardo:'eduardo',Roberto:'roberto',Diego:'diego',Tereza:'tereza','Secretária':'lucia','Apoio 1':'caio','Apoio 2':'bianca',Recepcionista:'camila',Diarista:'lourdes'};
 const NOME={'Secretária':'Lúcia','Apoio 1':'Caio','Apoio 2':'Bianca',Recepcionista:'Camila',Diarista:'Lourdes'};
 const mostra=n=>NOME[n]||n;
 const retrato=n=>{try{return globalThis.HC_CAMPAIGN_PORTRAITS?.[ID[n]]?.neutro||'';}catch{return '';}};
 const ela=n=>/^(Helena|Patrícia|Renata|Tereza|Secretária|Apoio 2|Recepcionista|Diarista)$/.test(n)?'ela':'ele';
 /* tipos de lugar: [ícone, nome, cor do pino] */
 const TIPO={cafe:['☕','Café','#c77b3b'],bebedouro:['💧','Bebedouro','#3b8a8a'],xerox:['🖨️','Xerox','#7a6bb0'],impressora:['🖨️','Impressora','#6b5fa0'],fax:['📠','Fax','#6b7785'],
  lanches:['🍫','Máquina de lanches','#b0607a'],arquivo:['🗄️','Arquivo','#a0763d'],estante:['📚','Estante','#5f8460'],servidor:['🖥️','Servidor','#2a4059'],servidor_botao:['🔘','Botão do servidor','#2a4059'],
  sofa:['🛋️','Sofá','#8a6d4a'],banheiro:['🚻','Banheiro','#8a8a8a'],celular:['📱','Celular no corredor','#4a7fb0'],colega:['💬','Conversar','#5f8460'],vitrine:['🚐','Vitrine da kombi','#c0392b'],reuniao:['☕','Reunião (sala 3)','#8d6410']};
 const tipoDe=t=>TIPO[t]||['📍',t,'#6b7785'];
 /* movimentos para os passos (os que existem em pé) */
 const CLIPES=[['idle','🧍','Parado'],['reach','🤲','Pegar / abrir'],['procurar','🗄️','Procurar'],['xerox','🖨️','Mexer na máquina'],['drink_pe','☕','Beber em pé'],['celular_pe','📱','Celular'],['fala_pe','💬','Conversar'],['telefone_pe','☎️','Telefone'],['botao','🔘','Apertar botão'],['palmas_pe','👏','Palmas'],['sim','👍','Sim'],['nao','👎','Não']];
 const clipe=c=>CLIPES.find(x=>x[0]===c)||[c,'🎬',c];
 const MAOS=[['📱','Celular',/^phone$/i,'asset-266'],['📄','Papel',/paper|folha|papel/i],['📁','Pasta',/folder|pasta|binder|fich/i],['☕','Xícara',/mug|cup|xícara|xicara|caneca/i,'asset-208'],['🥤','Lata',/can|lata|refri/i],['📕','Livro',/book|livro/i]];
 /* ganchos da história (só informação: quem decide é o Claude) */
 const HISTORIA={Arnaldo:'No dia 15, depois do "Sr. Otávio nunca vem", passa a manhã na sala de reunião 3. Depois da H26 mexe no arquivo do almoxarifado; depois do arco da luz verde vai ao servidor; depois da página de 1995, ao armário da sala.',
  'Patrícia':'Depois da H26 vai mais ao arquivo do almoxarifado.',Diego:'Depois do arco da luz verde vai mais à sala do servidor.'};

 let modo='cenario',sel=null,lugares=[],lugarSel=null,passoSel=0,andarVisto=-1,soDela=true,novoTipo=null,teste=null,montado=false,carregou=false;
 const aj=()=>(root().hcVidaAjustes??={moveis:{}}).moveis;

 function esperar(){if(!document.body.classList.contains('hce')||!ed()||!V()){setTimeout(esperar,700);return;}montar();}
 setTimeout(esperar,1200);

 function montar(){if(montado)return;montado=true;
  const esq=document.createElement('div');esq.className='hce hce-esq hce-vd';esq.id='hce-vd-esq';
  const dir=document.createElement('div');dir.className='hce hce-dir hce-vd';dir.id='hce-vd-dir';
  const pin=document.createElement('div');pin.className='hce hce-vd-pinos';pin.id='hce-vd-pinos';
  pin.innerHTML='<svg id="hce-vd-svg"></svg><div class="hce-vd-flutua"><button class="hce-bt ouro" data-v="novo">📍 Novo lugar</button><button class="hce-bt cinza" data-v="soDela"></button></div><div class="hce-vd-dica">✋ Arraste o pino para mudar o lugar · 🔄 puxe a seta dourada para girar</div>';
  document.body.append(esq,dir,pin);
  const baixo=document.querySelector('.hce-baixo');const rot=document.createElement('div');rot.className='hce-vd-rot';rot.id='hce-vd-rot';baixo?.append(rot);
  pin.addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(b)acao(b.dataset.v);});
  window.addEventListener('hce-modo',e=>trocar(e.detail));
  document.querySelector('.hce-topo [data-acao="salvar"]')?.addEventListener('click',salvar);
  /* no modo Vida o clique esquerdo no escritório não mexe nos móveis (só põe o lugar novo, se for o caso) */
  const cv=root().querySelector('canvas');
  cv.addEventListener('pointerdown',e=>{if(modo!=='vida'||e.button!==0)return;e.stopImmediatePropagation();e.preventDefault();
   if(novoTipo){const g=ed().pontoNoChao(e.clientX,e.clientY);if(g)criarLugar(novoTipo,g);novoTipo=null;desenharDir();return;}
   lugarSel=null;desenharDir();desenharRotina();},true);
  carregar().finally(()=>requestAnimationFrame(quadro));
 }

 function trocar(m){modo=m;document.body.classList.toggle('hce-m-vida',m==='vida');
  if(m==='vida'){try{ed().state.sel=null;}catch{}
   const d=$('#hce-dica');if(d)d.dataset.velho=d.textContent;
   if(!sel){const l=ed().npcsLista().filter(n=>n.name!=='Diarista');sel=l[0]?.name||null;}
   recalcular();desenharEsq();desenharDir();desenharRotina();}
  else{pararTeste();novoTipo=null;}
 }
 function recalcular(){try{andarVisto=V().andarAtual();lugares=V().lugares(andarVisto);}catch{lugares=[];}
  if(lugarSel){const k=chave(lugarSel);lugarSel=lugares.find(l=>chave(l)===k)||null;}}
 const chave=l=>l._k!=null?'f'+l._k:'m'+(l.nome||'')+'|'+l.tipo;

 /* ---------- esquerda: quem e para onde vai ---------- */
 function destinoRot(d){if(d.startsWith('colega:')){const n=d.slice(7);return ['💬','Conversar com '+(n==='Secretária'?'a Lúcia':/^(Renata|Helena|Patrícia|Tereza)$/.test(n)?'a '+n:'o '+mostra(n))];}
  const [ti,f]=d.split('@'),[t,id]=ti.split(':'),[ic,nm]=tipoDe(t);return [ic,nm+(id?' ('+id.replace(/_/g,' ')+')':'')+(f==='0'?' · térreo':f==='1'?' · 2º andar':'')];}
 function desenharEsq(){const box=$('#hce-vd-esq');if(!box)return;const lista=ed().npcsLista().filter(n=>n.name!=='Diarista');
  const P=V().PERFIS,perf=P[sel]||[];
  box.innerHTML=`<div class="hce-tit">👥 Quem</div>
   <div class="hce-vd-gente">${lista.map(n=>`<button class="hce-vd-av ${n.name===sel?'at':''}" data-np="${esc(n.name)}">${retrato(n.name)?`<img alt="" src="${retrato(n.name)}">`:`<i>${esc(mostra(n.name).slice(0,2).toUpperCase())}</i>`}<span>${esc(mostra(n.name))}</span></button>`).join('')}</div>
   <div class="hce-tit">🧭 Para onde ${ela(sel)} vai</div><div class="hce-sub" style="margin-top:-6px">Clique nas bolinhas: mais bolinhas, mais vezes.</div>
   <div class="hce-vd-dests">${perf.map(([d,p],i)=>{const [ic,nm]=destinoRot(d),q=Math.min(3,p);return `<div class="hce-vd-dest"><span>${ic}</span><b>${esc(nm)}</b><span class="hce-vd-dots">${[1,2,3].map(k=>`<u class="${k<=q?'on':''}" data-peso="${i}:${k}" title="${['às vezes','bastante','sempre'][k-1]}"></u>`).join('')}</span><button class="hce-vd-x" data-tira="${i}" title="Tirar">✕</button></div>`;}).join('')||'<div class="hce-vazio">Nenhum destino ainda</div>'}</div>
   <button class="hce-bt cinza" data-v="novoDest">➕ Novo destino</button><div id="hce-vd-novo"></div>`;
  box.querySelectorAll('[data-np]').forEach(b=>b.onclick=()=>{sel=b.dataset.np;pararTeste();desenharEsq();desenharDir();desenharRotina();});
  box.querySelectorAll('[data-peso]').forEach(u=>u.onclick=()=>{const [i,k]=u.dataset.peso.split(':').map(Number);perf[i][1]=k;desenharEsq();sujo();});
  box.querySelectorAll('[data-tira]').forEach(b=>b.onclick=()=>{perf.splice(+b.dataset.tira,1);desenharEsq();sujo();});
  box.querySelector('[data-v="novoDest"]').onclick=novoDestino;
 }
 function novoDestino(){const box=$('#hce-vd-novo'),P=V().PERFIS;if(box.innerHTML){box.innerHTML='';return;}
  const tipos=Object.keys(V().TIPOS).filter(t=>t!=='colega'),gente=ed().npcsLista().map(n=>n.name).filter(n=>n!==sel&&n!=='Diarista');
  box.innerHTML=`<div class="hce-card"><div class="hce-pil" id="hce-vd-andar"><button data-a="" class="at">Qualquer andar</button><button data-a="0">Térreo</button><button data-a="1">2º andar</button></div>
   <div class="hce-chips">${tipos.map(t=>`<button class="hce-chip" data-t="${t}">${tipoDe(t)[0]} ${esc(tipoDe(t)[1])}</button>`).join('')}</div>
   <div class="hce-sub">Conversar com:</div><div class="hce-chips">${gente.map(n=>`<button class="hce-chip" data-t="colega:${esc(n)}">💬 ${esc(mostra(n))}</button>`).join('')}</div></div>`;
  let andar='';box.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{andar=b.dataset.a;box.querySelectorAll('[data-a]').forEach(x=>x.classList.toggle('at',x===b));});
  box.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{const t=b.dataset.t,d=t.startsWith('colega:')?t:t+(andar?'@'+andar:'');(P[sel]??=[]).push([d,1]);desenharEsq();sujo();aviso('➕ Novo destino: '+destinoRot(d)[1]);});
 }

 /* ---------- meio: pinos ---------- */
 function quadro(){try{
   if(modo==='vida'){const E=ed(),R=root();
    if(V().andarAtual()!==andarVisto){recalcular();desenharDir();desenharRotina();}
    if(teste){V().tick(Math.min(.1,(performance.now()-teste.ult)/1000));teste.ult=performance.now();R.hcRedesenhar=true;
     const at=V().ativos();if(!at.length&&performance.now()-teste.t0>1500){pararTeste(true);}else marcarPasso();}
    pintarPinos();}
  }catch(e){}requestAnimationFrame(quadro);}
 function proj(x,z){const E=ed(),r=root().querySelector('canvas').getBoundingClientRect(),q=E.project({x,y:0,z});return {x:q.x*r.width,y:q.y*r.height,w:r.width,h:r.height,r};}
 const tiposDela=()=>new Set((V().PERFIS[sel]||[]).map(([d])=>d.startsWith('colega:')?'colega':d.split('@')[0].split(':')[0]));
 function pintarPinos(){const box=$('#hce-vd-pinos');if(!box)return;const r=root().querySelector('canvas').getBoundingClientRect(),br=box.getBoundingClientRect();
  const dela=tiposDela();const vivos=new Set();
  for(const l of lugares){const k=chave(l);vivos.add(k);let el=box.querySelector(`[data-k="${CSS.escape(k)}"]`);
   if(!el){el=document.createElement('div');el.className='hce-vd-pino';el.dataset.k=k;const [ic,nm,cor]=tipoDe(l.tipo);
    el.innerHTML=`<span style="background:${cor}"><em>${ic}</em></span><small>${esc(nm)}</small>`;el.title=(l.nome||l.id||nm)+'';box.append(el);ligarPino(el,l);}
   const p=proj(l.x,l.z),x=p.x+r.left-br.left,y=p.y+r.top-br.top,fora=x<10||y<30||x>br.width-10||y>br.height+10;
   el.style.display=fora?'none':'';el.style.left=x+'px';el.style.top=y+'px';
   el.classList.toggle('sel',lugarSel&&chave(lugarSel)===k);el.classList.toggle('apag',soDela&&!dela.has(l.tipo)&&!(l.tipo==='servidor_botao'&&dela.has('servidor')));}
  box.querySelectorAll('.hce-vd-pino').forEach(el=>{if(!vivos.has(el.dataset.k))el.remove();});
  /* seta de direção do lugar escolhido */
  const svg=$('#hce-vd-svg');if(!lugarSel||lugarSel.ang==null){svg.innerHTML='';return;}
  const a=lugarSel.ang,p0=proj(lugarSel.x,lugarSel.z),p1=proj(lugarSel.x+Math.sin(a)*.75,lugarSel.z+Math.cos(a)*.75);
  const ox=r.left-br.left,oy=r.top-br.top,x0=p0.x+ox,y0=p0.y+oy,x1=p1.x+ox,y1=p1.y+oy,ang=Math.atan2(y1-y0,x1-x0)*180/Math.PI;
  svg.innerHTML=`<line x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}" stroke="#e6ad2a" stroke-width="5" stroke-linecap="round"/><g transform="translate(${x1} ${y1}) rotate(${ang})" class="hce-vd-ponta"><path d="M-4,-11 L14,0 L-4,11 Z" fill="#e6ad2a" stroke="#b9851a" stroke-width="2"/><circle r="18" fill="transparent"/></g>`;
  const ponta=svg.querySelector('.hce-vd-ponta');ponta.onpointerdown=e=>{e.preventDefault();e.stopPropagation();ponta.setPointerCapture(e.pointerId);
   ponta.onpointermove=ev=>{const g=ed().pontoNoChao(ev.clientX,ev.clientY);if(!g)return;lugarSel.ang=Math.atan2(g.x-lugarSel.x,g.z-lugarSel.z);};
   ponta.onpointerup=()=>{ponta.onpointermove=null;gravarLugar(lugarSel);desenharDir();};};
 }
 function ligarPino(el,l0){el.onpointerdown=e=>{if(e.button!==0)return;e.preventDefault();e.stopPropagation();
   const l=lugares.find(q=>chave(q)===el.dataset.k)||l0;lugarSel=l;passoSel=0;desenharDir();desenharRotina();
   el.setPointerCapture(e.pointerId);let mexeu=false;const x0=e.clientX,y0=e.clientY;
   el.onpointermove=ev=>{if(!mexeu&&Math.hypot(ev.clientX-x0,ev.clientY-y0)<5)return;mexeu=true;const g=ed().pontoNoChao(ev.clientX,ev.clientY);if(g){l.x=+g.x.toFixed(3);l.z=+g.z.toFixed(3);}};
   el.onpointerup=()=>{el.onpointermove=null;if(mexeu){gravarLugar(l);if(!V().livre(l.x,l.z))aviso('⚠️ Esse ponto fica em cima de um móvel ou parede: a pessoa vai para o lugar livre mais perto.');}};};}
 function gravarLugar(l){const graus=l.ang==null?null:Math.round(l.ang*180/Math.PI);
  if(l._k!=null){const f=V().FIXOS[l._k];f.x=l.x;f.z=l.z;if(graus!=null)f.ang=graus;}
  else aj()[(l.nome||'')+'|'+l.tipo]={x:l.x,z:l.z,ang:graus};
  sujo();}
 function criarLugar(t,g){const F=V().FIXOS;F.push({tipo:t,andar:V().andarAtual(),x:+g.x.toFixed(3),z:+g.z.toFixed(3),ang:0,id:'novo_'+t+'_'+(F.length+1)});
  recalcular();lugarSel=lugares.find(l=>l._k===F.length-1)||null;desenharDir();desenharRotina();sujo();aviso('📍 Lugar novo: '+tipoDe(t)[1]+'. Puxe a seta dourada para dizer para onde a pessoa olha.');}
 function apagarLugar(){const l=lugarSel;if(!l)return;if(l._k!=null)V().FIXOS[l._k].off=true;else aj()[(l.nome||'')+'|'+l.tipo]={off:true};
  lugarSel=null;recalcular();desenharDir();desenharRotina();sujo();aviso('🗑️ Lugar tirado. Ninguém vai mais lá.');}
 function acao(v){
  if(v==='soDela'){soDela=!soDela;desenharDir();}
  else if(v==='novo'){novoTipo=novoTipo?null:'escolher';desenharDir();}
 }

 /* ---------- direita: o lugar escolhido e o passo escolhido ---------- */
 function tipoAtual(){return lugarSel?V().TIPOS[lugarSel.tipo]:null;}
 /* passos do lugar; sem "acoes" mostra o jeito de hoje e só grava quando o David mexe (criar=true) */
 function acoesDe(T,criar){if(!T)return [];if(Array.isArray(T.acoes)&&T.acoes.length)return T.acoes;const e=T.espera||[8,12];
  const v=[...(T.pegar?[{nome:'Pegar',clip:'reach',min:T.pegar,max:T.pegar}]:[]),{nome:clipe(T.clip||'idle')[2],clip:T.clip||'idle',min:e[0],max:e[1],objeto:T.objeto}];
  if(criar)T.acoes=v;return v;}
 function desenharDir(){const box=$('#hce-vd-dir');if(!box)return;
  const bt=$('[data-v="soDela"]');if(bt)bt.textContent=soDela?'👁 Só os lugares de '+mostra(sel||''):'👁 Todos os lugares';
  const nb=$('[data-v="novo"]');if(nb)nb.textContent=novoTipo?'✖ Cancelar lugar novo':'📍 Novo lugar';
  let h='';
  if(novoTipo){h=`<div class="hce-tit">📍 Lugar novo</div><div class="hce-card"><div class="hce-sub">${novoTipo==='escolher'?'1. Escolha o tipo:':'2. Agora clique no chão do escritório.'}</div><div class="hce-chips">${Object.keys(V().TIPOS).filter(t=>t!=='colega').map(t=>`<button class="hce-chip ${novoTipo===t?'at':''}" data-nt="${t}">${tipoDe(t)[0]} ${esc(tipoDe(t)[1])}</button>`).join('')}</div></div>`;}
  else if(!lugarSel){h=`<div class="hce-tit">👆 Nenhum lugar escolhido</div><div class="hce-card"><div class="hce-vazio"><b>📍</b>Clique num pino do escritório<br>para ver o que a pessoa faz lá.</div></div>`;}
  else{const l=lugarSel,T=tipoAtual()||{},[ic,nm]=tipoDe(l.tipo),graus=l.ang==null?'—':((Math.round(l.ang*180/Math.PI)%360)+360)%360+'°';
   const usam=ed().npcsLista().filter(n=>(V().PERFIS[n.name]||[]).some(([d])=>d.split('@')[0].split(':')[0]===l.tipo)).map(n=>mostra(n.name));
   h=`<div class="hce-card"><div class="hce-tit">${ic} ${esc(nm)}</div><div class="hce-sub">${esc((l.nome||l.id||'ponto fixo').replace(/_/g,' '))} · olha para ${graus}${l.andar?' · 2º andar':' · térreo'}</div>
    <div class="hce-sub">Quem vai: ${usam.length?esc(usam.join(', ')):'ninguém'}</div>
    <div class="hce-linha"><button class="hce-bt cinza" data-d="girar">↻ Girar 90°</button><button class="hce-bt verm" data-d="apagar">🗑️ Tirar</button></div></div>`;
   if(T.oculto)h+=`<div class="hce-card"><div class="hce-tit">🚻 Dentro do banheiro</div><div class="hce-sub">A pessoa entra, some e se ouve a torneira. Tempo lá dentro:</div>${faixa('esp',T.espera||[16,28])}</div>`;
   else if(T.sentado)h+=`<div class="hce-card"><div class="hce-tit">🛋️ Senta e toma algo</div><div class="hce-sub">A pessoa senta no assento e fica um tempo. Tempo sentada:</div>${faixa('esp',T.espera||[40,70])}</div>`;
   else{const A=acoesDe(T),a=A[Math.min(passoSel,A.length-1)]||A[0];
    h+=`<div class="hce-card"><div class="hce-tit">🔁 Passo ${Math.min(passoSel,A.length-1)+1} de ${A.length} <span class="hce-sub" style="margin-left:auto">vale para todo ${esc(nm.toLowerCase())}</span></div>
     <div class="hce-campo"><label>Nome do passo</label><input class="hce-busca" id="hce-vd-pnome" value="${esc(a.nome||'')}" maxlength="30"></div>
     <div class="hce-campo"><label>O que faz</label><div class="hce-vd-clipes">${CLIPES.map(([c,i,n])=>`<button class="hce-vd-cl ${a.clip===c?'at':''}" data-cl="${c}">${i}<span>${esc(n)}</span></button>`).join('')}</div></div>
     <div class="hce-campo"><label>Quanto tempo<b id="hce-vd-tv">${tempo(a)}</b></label>${faixa('passo',[a.min,a.max])}</div>
     <div class="hce-campo"><label>Na mão</label><div class="hce-linha">${maosBotoes(a)}</div></div>
     <div class="hce-linha"><button class="hce-bt cinza" data-d="esq" ${passoSel?'':'disabled'}>◀ Antes</button><button class="hce-bt cinza" data-d="dir" ${passoSel<A.length-1?'':'disabled'}>Depois ▶</button><button class="hce-bt verm" data-d="tiraPasso" ${A.length>1?'':'disabled'}>🗑️</button></div></div>`;}
   const SONS=[['','— sem som —'],['impressora','🖨️ Impressora'],['xerox','🖨️ Xerox'],['fax','📠 Fax'],['clique2','🥫 Máquina (clique)'],['bebedouro','💧 Bebedouro'],['torneira','🚰 Torneira'],['cafeteira','☕ Cafeteira'],['gole','☕ Gole'],['porta','🚪 Porta / gaveta'],['cadeira','🪑 Cadeira'],['celular','📱 Celular']];
   const EFS=[['','Nenhum'],['folha','📄 Folha saindo (xerox, impressora)'],['lata','🥫 Lata caindo (máquina)'],['copo','💧 Copo enchendo (bebedouro, café)'],...(T.efeito==='gaveta'?[['gaveta','🗄️ Gaveta abrindo (não faz nada no jogo)']]:[])];   /* v31: "gaveta" saiu da lista (as gavetas abrem pelo gaveta_140) */
   /* v31 (pedido do David): Som e Efeito num cartão só. Se o objeto do lugar tem som próprio (aba Cenário), é ele que toca no jogo:
      o cartão mostra esse som e guarda a escolha do tipo como "som de reserva" dos outros lugares sem som próprio. */
   const so=somDoObjeto(l),selSom=`<div class="hce-linha"><select class="hce-busca" id="hce-vd-som" style="flex:1">${SONS.map(([v,t])=>`<option value="${v}" ${(T.som||'')===v?'selected':''}>${t}</option>`).join('')}</select><button class="hce-bt verde" data-d="ouvir" title="Ouvir">▶</button></div>`;
   h+=`<div class="hce-card"><div class="hce-tit">🔔 Ao chegar <span class="hce-sub" style="margin-left:auto">todo ${esc(nm.toLowerCase())}</span></div>
    ${so?`<div class="hce-sub">🔊 Toca o som do objeto: <b>${esc(so.nome)}</b>. Para mudar, vá na aba Cenário.</div><div class="hce-linha"><button class="hce-bt verde" data-d="ouvirObj">▶ Ouvir</button></div>
    <details class="hce-sub" style="margin-top:6px"><summary style="cursor:pointer">Som de reserva (outros lugares de ${esc(nm.toLowerCase())} sem som próprio)</summary>${selSom}</details>`
    :`<div class="hce-campo"><label>🔊 Som deste lugar</label>${selSom}</div>`}
    <div class="hce-campo"><label>✨ Efeito</label><select class="hce-busca" id="hce-vd-ef">${EFS.map(([v,t])=>`<option value="${v}" ${(T.efeito||'')===v?'selected':''}>${t}</option>`).join('')}</select></div><div class="hce-sub">O efeito aparece no jogo na próxima build.</div></div>`;}
  h+=`<div class="hce-vd-info">🕒 <b>Quando acontece:</b> o Claude decide pela história.${HISTORIA[sel]?' '+esc(HISTORIA[sel]):''}</div>`;
  box.innerHTML=h;
  box.querySelectorAll('[data-nt]').forEach(b=>b.onclick=()=>{novoTipo=b.dataset.nt;desenharDir();aviso('👆 Clique no chão onde a pessoa vai ficar em pé');});
  box.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>botaoDir(b.dataset.d));
  box.querySelectorAll('[data-cl]').forEach(b=>b.onclick=()=>{const a=passoAtual();a.clip=b.dataset.cl;if(!a.nome||CLIPES.some(c=>c[2]===a.nome))a.nome=clipe(a.clip)[2];sujo();desenharDir();desenharRotina();});
  box.querySelectorAll('[data-mao]').forEach(b=>b.onclick=()=>{const a=passoAtual();a.objeto=b.dataset.mao||null;sujo();desenharDir();});
  box.querySelectorAll('[data-outro]').forEach(b=>b.onclick=()=>window.hceEscolherObjeto?.(id=>{passoAtual().objeto=id;sujo();desenharDir();}));
  const pn=$('#hce-vd-pnome');if(pn){pn.onkeydown=e=>e.stopPropagation();pn.oninput=()=>{passoAtual().nome=pn.value;desenharRotina();sujo();};}
  ligarFaixa('passo',(mn,mx)=>{const a=passoAtual();a.min=mn;a.max=mx;$('#hce-vd-tv').textContent=tempo(a);desenharRotina();sujo();});
  const vs=$('#hce-vd-som');if(vs)vs.onchange=()=>{const T=tipoAtual();if(vs.value)T.som=vs.value;else delete T.som;sujo();};
  const ve=$('#hce-vd-ef');if(ve)ve.onchange=()=>{const T=tipoAtual();if(ve.value)T.efeito=ve.value;else delete T.efeito;sujo();};
  ligarFaixa('esp',(mn,mx)=>{tipoAtual().espera=[mn,mx];sujo();});
 }
 const tempo=a=>(+a.min===+a.max?a.min:a.min+' a '+a.max)+' s';
 /* v31: o objeto do lugar (mesmo nome, o mais perto do alvo) e o som próprio dele, se tiver ("quando usam") — igual ao jogo (hceChegou) */
 function somDoObjeto(l){try{if(!l||!l.nome)return null;const E=ed(),F=E.floors?.[l.andar||0];if(!F?.pieces)return null;const ax=l.alvo?.x??l.x,az=l.alvo?.z??l.z;let p=null,d=1e9;
  for(const q of F.pieces){if(q.deleted||q.name!==l.nome)continue;const k=Math.hypot(q.cx+(q.dx||0)-ax,q.cz+(q.dz||0)-az);if(k<d){d=k;p=q;}}
  const s=p&&window.hceExtras?.()?.pecas?.[F.name+'|'+p.id]?.som;if(!s||(s.quando||'uso')!=='uso')return null;const ref=window.hceSom?.normal(s)||'';if(!ref)return null;
  return {ref,nome:String(window.hceSom?.nomeDe(ref)||ref).replace(/^[a-z]:/,'')};}catch{return null;}}
 /* v31: cada barra com o nome (mínimo / máximo): o NPC sorteia um tempo entre os dois */
 function faixa(id,[mn,mx]){const r=(k,v,t)=>`<label style="display:flex;flex-direction:column;flex:1;gap:2px;min-width:0"><span class="hce-sub">${t} <b id="hce-vd-${id}-${k}v">${String(v).replace('.',',')} s</b></span><input type="range" id="hce-vd-${id}-${k}" min="1" max="60" step="1" value="${v}"></label>`;return `<div class="hce-vd-faixa">${r('a',mn,'mínimo')}${r('b',mx,'máximo')}</div>`;}
 function ligarFaixa(id,fn){const a=$('#hce-vd-'+id+'-a'),b=$('#hce-vd-'+id+'-b');if(!a||!b)return;const f=()=>{let x=+a.value,y=+b.value;if(x>y){if(document.activeElement===a)b.value=y=x;else a.value=x=y;}const va=$('#hce-vd-'+id+'-av'),vb=$('#hce-vd-'+id+'-bv');if(va)va.textContent=x+' s';if(vb)vb.textContent=y+' s';fn(x,y);};a.oninput=f;b.oninput=f;}
 function maosBotoes(a){const cat=(ed().catalog||[]).filter(o=>!/case|shelf|estante|prateleira|rack|cabinet/i.test(o.name)&&(!o.size||Math.max(...o.size)<.5)),ach=MAOS.map(([ic,nm,re,id])=>{const it=(id&&cat.find(o=>o.id===id))||cat.find(o=>re.test(o.name));return it?[ic,nm,it.id]:null;}).filter(Boolean);
  return `<button class="hce-mao ${!a.objeto?'at':''}" data-mao="">nada</button>`+ach.map(([ic,nm,id])=>`<button class="hce-mao ${a.objeto===id?'at':''}" data-mao="${esc(id)}">${ic} ${esc(nm)}</button>`).join('')+(a.objeto&&!ach.some(x=>x[2]===a.objeto)?`<button class="hce-mao at" data-mao="${esc(a.objeto)}">⭐ ${esc(String(window.hceApelidoCatalogo?.(a.objeto)||a.objeto).replace(/_/g,' ').slice(0,16))}</button>`:'')+`<button class="hce-mao" data-outro="1">＋ outro</button>`;}
 function passoAtual(){const A=acoesDe(tipoAtual(),true);passoSel=Math.min(passoSel,A.length-1);return A[passoSel];}
 function botaoDir(d){const A=acoesDe(tipoAtual(),d!=='girar'&&d!=='apagar');
  if(d==='girar'){lugarSel.ang=((lugarSel.ang??0)+Math.PI/2)%(Math.PI*2);gravarLugar(lugarSel);}
  else if(d==='apagar'){apagarLugar();return;}
  else if(d==='ouvirObj'){const so=somDoObjeto(lugarSel);if(so)window.hceSom?.tocar(so.ref);return;}
  else if(d==='ouvir'){const s=tipoAtual()?.som;if(s)window.hceSom?.tocar('p:'+s);else aviso('Escolha um som');return;}
  else if(d==='esq'&&passoSel>0){[A[passoSel-1],A[passoSel]]=[A[passoSel],A[passoSel-1]];passoSel--;sujo();}
  else if(d==='dir'&&passoSel<A.length-1){[A[passoSel+1],A[passoSel]]=[A[passoSel],A[passoSel+1]];passoSel++;sujo();}
  else if(d==='tiraPasso'&&A.length>1){A.splice(passoSel,1);passoSel=Math.max(0,passoSel-1);sujo();}
  desenharDir();desenharRotina();}

 /* ---------- embaixo: a rotina em passos e o teste ---------- */
 function desenharRotina(){const box=$('#hce-vd-rot');if(!box)return;const l=lugarSel,T=tipoAtual();
  let h='<span class="hce-tit" style="white-space:nowrap">🔁 Rotina</span><div class="hce-vd-passos">';
  if(!l)h+='<span class="hce-sub">Escolha um lugar (pino) para ver e montar a rotina</span>';
  else if(T?.sentado)h+=`<span class="hce-vd-pa">🧍 Levantar</span><span class="hce-vd-fl">›</span><span class="hce-vd-pa">🚶 Até o sofá</span><span class="hce-vd-fl">›</span><span class="hce-vd-pa at">🛋️ Senta e toma algo <small>${(T.espera||[40,70]).join('–')} s</small></span><span class="hce-vd-fl">›</span><span class="hce-vd-pa">🪑 Voltar</span>`;
  else if(T?.oculto)h+=`<span class="hce-vd-pa">🧍 Levantar</span><span class="hce-vd-fl">›</span><span class="hce-vd-pa">🚶 Até o banheiro</span><span class="hce-vd-fl">›</span><span class="hce-vd-pa at">🚻 Fica lá dentro <small>${(T.espera||[16,28]).join('–')} s</small></span><span class="hce-vd-fl">›</span><span class="hce-vd-pa">🪑 Voltar</span>`;
  else{const A=acoesDe(T);h+=`<span class="hce-vd-pa" data-f="levantar">🧍 Levantar</span><span class="hce-vd-fl">›</span><span class="hce-vd-pa" data-f="andar">🚶 Até ${esc(tipoDe(l.tipo)[1].toLowerCase())}</span>`+
    A.map((a,i)=>`<span class="hce-vd-fl">›</span><button class="hce-vd-pa ${i===passoSel?'at':''}" data-p="${i}">${clipe(a.clip)[1]} ${esc(a.nome||clipe(a.clip)[2])} <small>${+a.min===+a.max?a.min:a.min+'–'+a.max} s</small></button>`).join('')+
    `<button class="hce-vd-pa mais" data-p="+" title="Mais um passo">➕</button><span class="hce-vd-fl">›</span><span class="hce-vd-pa" data-f="volta">🪑 Voltar</span>`;}
  h+=`</div><button class="hce-bt verde" data-t="solo" ${l?'':'disabled'}>${teste?.tipo==='solo'?'⏹ Parar':'▶ Testar só '+esc(mostra(sel||''))}</button><button class="hce-bt cinza" data-t="todos">${teste?.tipo==='todos'?'⏹ Parar':'👥 Com todos'}</button>`;
  box.innerHTML=h;
  box.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{const A=acoesDe(tipoAtual(),b.dataset.p==='+');if(b.dataset.p==='+'){A.splice(passoSel+1,0,{nome:'Parado',clip:'idle',min:2,max:2});passoSel++;sujo();}else passoSel=+b.dataset.p;desenharDir();desenharRotina();});
  box.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>testar(b.dataset.t));
 }
 function marcarPasso(){if(teste?.tipo!=='solo')return;const p=V().passo(sel);const box=$('#hce-vd-rot');if(!p||!box)return;
  box.querySelectorAll('.hce-vd-pa').forEach(x=>x.classList.remove('vivo'));
  let alvo=null;if(p.f==='acao')alvo=box.querySelector(`[data-p="${p.ak||0}"]`);else if(p.f==='levantar')alvo=box.querySelector('[data-f="levantar"]');else if(p.f==='sentar'||(p.f==='andar'&&p.k>=p.total-2))alvo=box.querySelector('[data-f="volta"]');else alvo=box.querySelector('[data-f="andar"]');
  alvo?.classList.add('vivo');}
 function testar(tipo){if(teste){const era=teste.tipo;pararTeste();if(era===tipo)return;}
  const R=root();
  if(tipo==='solo'){if(!lugarSel||!sel)return;R.hceVidaTeste='solo';R.hceSolo=sel;const r=V().sair(sel,{...lugarSel});
   if(r!=='ok'){R.hceVidaTeste=null;R.hceSolo=null;aviso(r==='falhou'?'⚠️ Não achei caminho até esse lugar. Mude o pino para um lugar livre.':'⚠️ Não consegui começar o teste.');return;}
   aviso('▶ '+mostra(sel)+' vai até '+tipoDe(lugarSel.tipo)[1].toLowerCase()+' e volta. Os outros ficam escondidos.');}
  else{R.hceVidaTeste='todos';R.hceSolo=null;const k=V().todos();if(!k){R.hceVidaTeste=null;aviso('⚠️ Ninguém pôde sair agora.');return;}aviso('👥 '+k+' pessoas saíram da mesa. Veja se alguém se esbarra.');}
  teste={tipo,t0:performance.now(),ult:performance.now()};desenharRotina();}
 function pararTeste(acabou){const R=root();if(!teste&&!R?.hceVidaTeste)return;try{V().parar();}catch{}if(R){R.hceVidaTeste=null;R.hceSolo=null;R.hcRedesenhar=true;}const era=teste;teste=null;desenharRotina();
  if(acabou&&era)aviso(era.tipo==='solo'?'✅ '+mostra(sel)+' voltou para a mesa.':'✅ Todos voltaram para a mesa.');}

 /* ---------- guardar: banco da página (o Claude lê e leva para o jogo) ---------- */
 let sujoT=0;function sujo(){sujoT=Date.now();V()&&(V().lugares&&(root().hceVidaSujo=true));}
 function exportar(){const T={};for(const [k,t] of Object.entries(V().TIPOS)){const {clip,espera,objeto,acoes,oculto,som,efeito,sentado,pegar}=t;T[k]={clip,espera,objeto,acoes,oculto,som,efeito,sentado,pegar};}
  return {versao:1,tipos:T,perfis:V().PERFIS,fixos:V().FIXOS.map(({_k,...f})=>f),moveis:aj()};}
 window.hceVidaDados=()=>{try{return V()?exportar():null;}catch{return null;}};   /* cópia completa (⬇ .json) */
 async function banco(){try{return window.claude?.use?await claude.use('db'):null;}catch{return null;}}
 async function salvar(){const db=await banco();if(!db)return;try{await db.doc('vida/ajustes').set({dados:JSON.stringify(exportar()),quando:new Date().toISOString()});root().hceVidaSujo=false;}catch(e){aviso('⚠️ A aba Vida não foi salva ('+(e?.code||'erro')+')');}}
 async function carregar(){const db=await banco();if(!db||carregou)return;carregou=true;
  try{const s=await db.doc('vida/ajustes').get();if(!s.exists)return;const d=JSON.parse(s.data().dados||'{}'),v=V();
   for(const [k,t] of Object.entries(d.tipos||{})){v.TIPOS[k]=Object.assign(v.TIPOS[k]||{},Object.fromEntries(Object.entries(t).filter(([,x])=>x!==undefined)));}
   if(d.perfis){for(const k of Object.keys(v.PERFIS))delete v.PERFIS[k];Object.assign(v.PERFIS,d.perfis);}
   if(Array.isArray(d.fixos)){v.FIXOS.length=0;v.FIXOS.push(...d.fixos);}
   Object.assign(aj(),d.moveis||{});
  }catch(e){aviso('⚠️ Não consegui abrir a aba Vida salva; fiquei com a do jogo.');}}
})();
