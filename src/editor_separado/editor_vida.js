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
 const CLIPES=[['idle','🧍','Parado'],['reach','🤲','Pegar / abrir'],['procurar','🗄️','Procurar'],['xerox','🖨️','Mexer na máquina'],['drink_pe','☕','Beber em pé'],['celular_pe','📱','Celular'],['fala_pe','💬','Conversar'],['telefone_pe','☎️','Telefone'],['botao','🔘','Apertar botão'],['palmas_pe','👏','Palmas'],['sim','👍','Sim'],['nao','👎','Não'],['concordar','🙂','Concordar'],['feliz','🙌','Gesto feliz'],['olhar','👀','Olhar para o lado']];   /* v39: gestos novos (Gestures Pack) */
 const clipe=c=>CLIPES.find(x=>x[0]===c)||[c,'🎬',c];
 const MAOS=[['📱','Celular',/^phone$/i,'asset-266'],['📄','Papel',/paper|folha|papel/i],['📁','Pasta',/folder|pasta|binder|fich/i],['☕','Xícara',/mug|cup|xícara|xicara|caneca/i,'asset-208'],['🥤','Lata',/can|lata|refri/i],['📕','Livro',/book|livro/i]];
 /* ganchos da história (só informação: quem decide é o Claude) */
 const HISTORIA={Arnaldo:'No dia 15, depois do "Sr. Otávio nunca vem", passa a manhã na sala de reunião 3. Depois da H26 mexe no arquivo do almoxarifado; depois do arco da luz verde vai ao servidor; depois da página de 1995, ao armário da sala.',
  'Patrícia':'Depois da H26 vai mais ao arquivo do almoxarifado.',Diego:'Depois do arco da luz verde vai mais à sala do servidor.'};

 let modo='cenario',sel=null,lugares=[],lugarSel=null,passoSel=0,andarVisto=-1,soDela=true,novoTipo=null,pontoNovo=null,teste=null,passeioEd=null,pontoConv=null,montado=false,carregou=false;
 const aj=()=>(root().hcVidaAjustes??={moveis:{}}).moveis;

 function esperar(){if(!document.body.classList.contains('hce')||!ed()||!V()){setTimeout(esperar,700);return;}montar();}
 setTimeout(esperar,1200);

 function montar(){if(montado)return;montado=true;
  const esq=document.createElement('div');esq.className='hce hce-esq hce-vd';esq.id='hce-vd-esq';
  const dir=document.createElement('div');dir.className='hce hce-dir hce-vd';dir.id='hce-vd-dir';
  const pin=document.createElement('div');pin.className='hce hce-vd-pinos';pin.id='hce-vd-pinos';
  pin.innerHTML='<svg id="hce-vd-svg"></svg><div class="hce-vd-flutua"><button class="hce-bt ouro" data-v="novo">📍 Novo lugar</button><button class="hce-bt cinza" data-v="soDela"></button></div><div class="hce-vd-dica">✋ Arraste o pino para mudar o lugar · ↻ puxe a bolinha dourada na frente do boneco para girar</div>';
  document.body.append(esq,dir,pin);
  const baixo=document.querySelector('.hce-baixo');const rot=document.createElement('div');rot.className='hce-vd-rot';rot.id='hce-vd-rot';baixo?.append(rot);
  pin.addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(b)acao(b.dataset.v);});
  window.addEventListener('hce-modo',e=>trocar(e.detail));
  document.querySelector('.hce-topo [data-acao="salvar"]')?.addEventListener('click',salvar);
  /* no modo Vida o clique esquerdo no escritório não mexe nos móveis (só põe o lugar novo, se for o caso) */
  const cv=root().querySelector('canvas');
  cv.addEventListener('pointerdown',e=>{if(modo!=='vida'||e.button!==0)return;e.stopImmediatePropagation();e.preventDefault();
   if(pontoConv!=null){const g=ed().pontoNoChao(e.clientX,e.clientY),en=V().PERFIS[sel]?.[pontoConv];if(g&&en){en[2]={x:+g.x.toFixed(3),z:+g.z.toFixed(3),andar:V().andarAtual()};sujo();aviso('📌 Pronto: '+mostra(sel)+' vai parar aqui para conversar com '+colNome(en[0])+'. Dá para arrastar a bolinha 💬.');}pontoConv=null;desenharEsq();return;}   /* [v46] ponto da conversa */
   if(novoTipo==='escolher'){const g=ed().pontoNoChao(e.clientX,e.clientY);if(g){pontoNovo={g,andar:V().andarAtual()};desenharDir();aviso('📍 Lugar marcado. Agora escolha o tipo, na coluna da direita.');}return;}   /* [v48] clicou no chão antes de escolher o tipo: guarda o ponto (antes criava um lugar sem tipo e travava) */
   if(novoTipo){const g=ed().pontoNoChao(e.clientX,e.clientY);if(g)criarLugar(novoTipo,g);novoTipo=null;desenharDir();return;}
   lugarSel=null;desenharDir();desenharRotina();},true);
  carregar().finally(()=>requestAnimationFrame(quadro));
 }

 window.hceVidaPessoa=n=>{if(n&&n!=='Diarista')sel=n;};   /* [v44] volta da tela da mesa com a mesma pessoa */
 function trocar(m){modo=m;document.body.classList.toggle('hce-m-vida',m==='vida');
  if(m==='vida'){try{ed().state.sel=null;}catch{}
   const d=$('#hce-dica');if(d)d.dataset.velho=d.textContent;
   if(!sel){const l=ed().npcsLista().filter(n=>n.name!=='Diarista');sel=l[0]?.name||null;}
   recalcular();desenharEsq();desenharDir();desenharRotina();}
  else{pararTeste();novoTipo=null;pontoConv=null;const R=root();if(R){R.hceBoneco=null;R.hcRedesenhar=true;}}
 }
 function recalcular(){try{andarVisto=V().andarAtual();lugares=V().lugares(andarVisto);}catch{lugares=[];}
  if(lugarSel){const k=chave(lugarSel);lugarSel=lugares.find(l=>chave(l)===k)||null;}}
 const chave=l=>l._k!=null?'f'+l._k:'m'+(l.nome||'')+'|'+l.tipo;

 /* ---------- esquerda: quem e para onde vai ---------- */
 /* [v46] nome curto do colega (a linha cortava "Conversar com a ...") */
 function colNome(d){const n=String(d).slice(7);return n==='Secretária'?'Lúcia':mostra(n);}
 function destinoRot(d){if(d.startsWith('colega:')){const n=d.slice(7);return ['💬','Conversar com '+(n==='Secretária'?'a Lúcia':/^(Renata|Helena|Patrícia|Tereza)$/.test(n)?'a '+n:'o '+mostra(n))];}
  const [ti,f]=d.split('@'),[t,id]=ti.split(':'),[ic,nm]=tipoDe(t);return [ic,nm+(id?' ('+id.replace(/_/g,' ')+')':'')+(f==='0'?' · térreo':f==='1'?' · 2º andar':'')];}
 function desenharEsq(){const box=$('#hce-vd-esq');if(!box)return;const lista=ed().npcsLista().filter(n=>n.name!=='Diarista');
  const P=V().PERFIS,perf=P[sel]||[];
  box.innerHTML=`<div class="hce-tit">👥 Quem</div>
   <div class="hce-vd-gente">${lista.map(n=>`<button class="hce-vd-av ${n.name===sel?'at':''}" data-np="${esc(n.name)}">${retrato(n.name)?`<img alt="" src="${retrato(n.name)}">`:`<i>${esc(mostra(n.name).slice(0,2).toUpperCase())}</i>`}<span>${esc(mostra(n.name))}</span></button>`).join('')}</div>
   <button class="hce-bt cinza hce-vd-mesa" data-v="mesa" title="Lugar na mesa, direção, animação de quando está parada e objeto na mão">📍 Mudar ${esc(mostra(sel))} de lugar</button>
   <div class="hce-tit">🧭 Para onde ${ela(sel)} vai</div><div class="hce-sub" style="margin-top:-6px">Clique nas bolinhas: mais bolinhas, mais vezes.</div>
   <div class="hce-vd-dests">${perf.map(([d,p],i)=>{const pas=String(d).startsWith('passeio'),col=!pas&&String(d).startsWith('colega:'),pt=col&&perf[i][2]&&!Array.isArray(perf[i][2])?perf[i][2]:null,[ic,nm]=pas?pasRot(perf[i]):destinoRot(d),q=Math.min(3,p);return `<div class="hce-vd-dest${pas?' hce-vd-pasrow'+(i===passeioEd?' at':''):''}" ${pas?'data-pas="'+i+'" title="Clique para editar o passeio"':''}><span>${ic}</span><b title="${esc(nm)}">${esc(col?'Com '+colNome(d):nm)}</b>${col?`<button class="hce-vd-cpt${pt?' on':''}${pontoConv===i?' esc':''}" data-cpt="${i}" title="${pontoConv===i?'Agora clique no chão do escritório':pt?'Ponto da conversa escolhido. Clique para escolher outro':'Escolher onde '+esc(mostra(sel))+' para para conversar (sem ponto: escolhe sozinha perto da mesa)'}">${pontoConv===i?'👆':pt?'📌':'📍'}</button>${pt?`<button class="hce-vd-x" data-cauto="${i}" title="Voltar ao automático">↺</button>`:''}`:''}<span class="hce-vd-dots">${[1,2,3].map(k=>`<u class="${k<=q?'on':''}" data-peso="${i}:${k}" title="${['às vezes','bastante','sempre'][k-1]}"></u>`).join('')}</span><button class="hce-vd-x" data-tira="${i}" title="Tirar">✕</button></div>`;}).join('')||'<div class="hce-vazio">Nenhum destino ainda</div>'}</div>
   <div class="hce-linha"><button class="hce-bt cinza" data-v="novoDest">➕ Novo destino</button><button class="hce-bt cinza" data-v="novoPas" title="Várias bolinhas em sequência e depois a mesa">🔗 Novo passeio</button></div><div id="hce-vd-novo"></div>${pasHtml(perf)}`;
  const bm=box.querySelector('[data-v="mesa"]');if(bm)bm.onclick=()=>window.hceAbrirMesa?.(sel);   /* [v44] a Equipe mora dentro da Vida */
  box.querySelectorAll('[data-np]').forEach(b=>b.onclick=()=>{sel=b.dataset.np;passeioEd=null;pontoConv=null;pararTeste();desenharEsq();desenharDir();desenharRotina();});
  box.querySelectorAll('[data-peso]').forEach(u=>u.onclick=()=>{const [i,k]=u.dataset.peso.split(':').map(Number);perf[i][1]=k;desenharEsq();sujo();});
  box.querySelectorAll('[data-tira]').forEach(b=>b.onclick=()=>{perf.splice(+b.dataset.tira,1);passeioEd=null;pontoConv=null;desenharEsq();sujo();});
  box.querySelectorAll('[data-cpt]').forEach(b=>b.onclick=()=>{const i=+b.dataset.cpt;pontoConv=pontoConv===i?null:i;lugarSel=null;novoTipo=null;desenharEsq();desenharDir();if(pontoConv!=null)aviso('👆 Clique no chão onde '+mostra(sel)+' vai parar para conversar com '+colNome(perf[i][0])+'. Se o colega fica no outro andar, troque de andar antes.');});
  box.querySelectorAll('[data-cauto]').forEach(b=>b.onclick=()=>{const e=perf[+b.dataset.cauto];if(e)e.length=2;desenharEsq();sujo();aviso('↺ Automático: '+mostra(sel)+' escolhe sozinha um lado livre perto da mesa do colega.');});
  box.querySelector('[data-v="novoDest"]').onclick=novoDestino;
  ligarPas(box,perf);
 }
 function novoDestino(){const box=$('#hce-vd-novo'),P=V().PERFIS;if(box.innerHTML){box.innerHTML='';return;}
  const tipos=Object.keys(V().TIPOS).filter(t=>t!=='colega'),gente=ed().npcsLista().map(n=>n.name).filter(n=>n!==sel&&n!=='Diarista');
  box.innerHTML=`<div class="hce-card"><div class="hce-pil" id="hce-vd-andar"><button data-a="" class="at">Qualquer andar</button><button data-a="0">Térreo</button><button data-a="1">2º andar</button></div>
   <div class="hce-chips">${tipos.map(t=>`<button class="hce-chip" data-t="${t}">${tipoDe(t)[0]} ${esc(tipoDe(t)[1])}</button>`).join('')}</div>
   <div class="hce-sub">Conversar com:</div><div class="hce-chips">${gente.map(n=>`<button class="hce-chip" data-t="colega:${esc(n)}">💬 ${esc(mostra(n))}</button>`).join('')}</div></div>`;
  let andar='';box.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{andar=b.dataset.a;box.querySelectorAll('[data-a]').forEach(x=>x.classList.toggle('at',x===b));});
  box.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{const t=b.dataset.t,d=t.startsWith('colega:')?t:t+(andar?'@'+andar:'');(P[sel]??=[]).push([d,1]);desenharEsq();sujo();aviso('➕ Novo destino: '+destinoRot(d)[1]);});
 }

 /* ---------- [v45] passeio: várias bolinhas em sequência e depois a mesa (David, 05/12). No perfil: ['passeio:<id>', peso, [paradas]] ---------- */
 const parRot=s=>s.colega?['💬','Conversar com '+mostra(s.colega)]:[tipoDe(s.tipo)[0],tipoDe(s.tipo)[1]+(s.andar?' · 2º andar':' · térreo')];
 function pasRot(e){const ps=e[2]||[];return ['🔗',ps.length?'Passeio: '+ps.map(s=>s.colega?mostra(s.colega):tipoDe(s.tipo)[1].toLowerCase()).join(' → '):'Passeio (sem paradas)'];}
 function pasHtml(perf){const e=passeioEd!=null&&perf[passeioEd];if(!e||!String(e[0]).startsWith('passeio')){passeioEd=null;return '';}const ps=e[2]??=[];
  const gente=ed().npcsLista().map(n=>n.name).filter(n=>n!==sel&&n!=='Diarista');
  return `<div class="hce-card hce-vd-pas"><div class="hce-tit">🔗 Passeio de ${esc(mostra(sel))}</div>
   <div class="hce-sub">👆 Clique nas bolinhas do escritório, na ordem. Em cada uma ${ela(sel)} faz o que está na rotina daquela bolinha.</div>
   <ol class="hce-vd-pasl">${ps.map((s,i)=>{const [ic,nm]=parRot(s);return `<li><span>${ic}</span><b>${esc(nm)}</b><button data-pm="${i}:-1" title="Mais cedo" ${i?'':'disabled'}>↑</button><button data-pm="${i}:1" title="Mais tarde" ${i<ps.length-1?'':'disabled'}>↓</button><button data-px="${i}" title="Tirar esta parada">✕</button></li>`;}).join('')}<li class="fim"><span>🪑</span><b>Volta para a mesa</b></li></ol>
   <div class="hce-sub">Também dá para parar e conversar com:</div><div class="hce-chips">${gente.map(n=>`<button class="hce-chip" data-pc="${esc(n)}">💬 ${esc(mostra(n))}</button>`).join('')}</div>
   <div class="hce-linha"><button class="hce-bt verde" data-v="pasTesta">▶ Testar passeio</button><button class="hce-bt cinza" data-v="pasOk">✓ Pronto</button></div></div>`;}
 function ligarPas(box,perf){
  box.querySelector('[data-v="novoPas"]').onclick=()=>{(V().PERFIS[sel]??=[]).push(['passeio:'+Date.now().toString(36),1,[]]);passeioEd=V().PERFIS[sel].length-1;desenharEsq();sujo();aviso('🔗 Passeio novo: clique nas bolinhas do escritório, na ordem.');};
  box.querySelectorAll('[data-pas]').forEach(r=>r.onclick=ev=>{if(ev.target.closest('[data-peso],[data-tira]'))return;const i=+r.dataset.pas;passeioEd=passeioEd===i?null:i;desenharEsq();});
  const e=passeioEd!=null&&perf[passeioEd];if(!e)return;const ps=e[2];
  box.querySelectorAll('[data-pm]').forEach(b=>b.onclick=()=>{const [i,d]=b.dataset.pm.split(':').map(Number),j=i+d;if(j<0||j>=ps.length)return;[ps[i],ps[j]]=[ps[j],ps[i]];desenharEsq();sujo();});
  box.querySelectorAll('[data-px]').forEach(b=>b.onclick=()=>{ps.splice(+b.dataset.px,1);desenharEsq();sujo();});
  box.querySelectorAll('[data-pc]').forEach(b=>b.onclick=()=>{ps.push({colega:b.dataset.pc});desenharEsq();sujo();});
  box.querySelector('[data-v="pasTesta"]').onclick=pasTestar;
  box.querySelector('[data-v="pasOk"]').onclick=()=>{passeioEd=null;desenharEsq();};}
 function pasAdd(l){const e=V().PERFIS[sel]?.[passeioEd];if(!e)return;const {_k,...s}=l;(e[2]??=[]).push(JSON.parse(JSON.stringify(s)));desenharEsq();sujo();aviso('➕ '+parRot(s)[1]+' entrou no passeio');}
 function pasTestar(){const e=V().PERFIS[sel]?.[passeioEd];if(!e?.[2]?.length){aviso('Ponha pelo menos uma parada (clique numa bolinha).');return;}if(teste)pararTeste();
  const R=root();R.hceVidaTeste='solo';R.hceSolo=sel;const r=V().sair(sel,{tipo:'passeio',paradas:e[2]});
  if(r!=='ok'){R.hceVidaTeste=null;R.hceSolo=null;aviso('⚠️ Não consegui começar o passeio ('+r+').');return;}
  aviso('▶ '+mostra(sel)+' faz o passeio e volta para a mesa. Os outros ficam escondidos.');teste={tipo:'solo',t0:performance.now(),ult:performance.now()};desenharRotina();}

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
   el.classList.toggle('sel',!!(lugarSel&&chave(lugarSel)===k));el.classList.toggle('apag',!!(passeioEd==null&&soDela&&((!dela.has(l.tipo)&&!(l.tipo==='servidor_botao'&&dela.has('servidor')))||(l.quem?.length&&!l.quem.includes(sel)))));}   /* v37: !! — toggle com undefined inverte a cada quadro (as bolinhas piscavam) */
  /* [v46] bolinha 💬 nos pontos de conversa escolhidos (só da pessoa da lista) */
  (V().PERFIS[sel]||[]).forEach(en=>{const pt=en[2];if(!String(en[0]).startsWith('colega:')||!pt||Array.isArray(pt)||(pt.andar!=null&&pt.andar!==andarVisto))return;const k='conv|'+sel+'|'+en[0];vivos.add(k);let el=box.querySelector(`[data-k="${CSS.escape(k)}"]`);
   if(!el){el=document.createElement('div');el.className='hce-vd-pino';el.dataset.k=k;el.innerHTML=`<span style="background:#8a63d2"><em>💬</em></span><small>${esc(colNome(en[0]))}</small>`;el.title='Aqui '+mostra(sel)+' para para conversar com '+colNome(en[0])+'. Arraste para mudar.';box.append(el);ligarConv(el,en);}
   const p=proj(pt.x,pt.z),x=p.x+r.left-br.left,y=p.y+r.top-br.top,fora=x<10||y<30||x>br.width-10||y>br.height+10;el.style.display=fora?'none':'';el.style.left=x+'px';el.style.top=y+'px';});
  box.querySelectorAll('.hce-vd-pino').forEach(el=>{if(!vivos.has(el.dataset.k))el.remove();});
  /* [v33] boneco no lugar escolhido: a pessoa da lista, de pé, olhando para onde vai ficar (no lugar da seta).
     A bolinha dourada na frente dele gira (qualquer ângulo). O desenho é feito uma vez; a cada quadro só muda a posição. */
  const svg=$('#hce-vd-svg'),R=root();
  if(!lugarSel||teste){svg.style.display='none';if(R?.hceBoneco){R.hceBoneco=null;R.hcRedesenhar=true;}return;}
  if(lugarSel.ang==null)lugarSel.ang=0;
  const a=lugarSel.ang,p0=proj(lugarSel.x,lugarSel.z),p1=proj(lugarSel.x+Math.sin(a)*.8,lugarSel.z+Math.cos(a)*.8);
  const ox=r.left-br.left,oy=r.top-br.top,x0=p0.x+ox,y0=p0.y+oy,x1=p1.x+ox,y1=p1.y+oy;
  if(R){const T=tipoAtual()||{},A=(T.oculto||T.sentado)?[]:acoesDe(T),pa=A[Math.min(passoSel,A.length-1)];const nb={nome:sel,x:lugarSel.x,z:lugarSel.z,ang:a,clip:pa?.clip||'idle'},ob=R.hceBoneco;if(!ob||ob.nome!==nb.nome||ob.x!==nb.x||ob.z!==nb.z||ob.ang!==nb.ang||ob.clip!==nb.clip){R.hceBoneco=nb;R.hcRedesenhar=true;}}   /* v36: só redesenha quando muda (antes era a cada quadro e as bolinhas tremiam) */
  if(!svg.querySelector('.hce-vd-giro')){svg.innerHTML='<line class="hce-vd-giro-l" stroke="#e6ad2a" stroke-width="2" stroke-dasharray="4 4"/><g class="hce-vd-giro" style="pointer-events:auto;cursor:grab"><circle r="13" fill="#e6ad2a" stroke="#fff" stroke-width="2"/><text text-anchor="middle" dy="5" font-size="15" fill="#fff" style="pointer-events:none">↻</text><circle r="22" fill="transparent"/></g>';
   const g=svg.querySelector('.hce-vd-giro');g.onpointerdown=e=>{e.preventDefault();e.stopPropagation();g.setPointerCapture(e.pointerId);
    g.onpointermove=ev=>{const q=ed().pontoNoChao(ev.clientX,ev.clientY);if(!q||!lugarSel)return;lugarSel.ang=Math.atan2(q.x-lugarSel.x,q.z-lugarSel.z);mostraGiro();};
    g.onpointerup=()=>{g.onpointermove=null;if(lugarSel){gravarLugar(lugarSel);desenharDir();}};};}
  svg.style.display='';const l=svg.querySelector('.hce-vd-giro-l');l.setAttribute('x1',x0);l.setAttribute('y1',y0);l.setAttribute('x2',x1);l.setAttribute('y2',y1);
  svg.querySelector('.hce-vd-giro').setAttribute('transform',`translate(${x1} ${y1})`);
 }
 function ligarPino(el,l0){el.onpointerdown=e=>{if(e.button!==0)return;e.preventDefault();e.stopPropagation();
   const l=lugares.find(q=>chave(q)===el.dataset.k)||l0;lugarSel=l;passoSel=0;desenharDir();desenharRotina();
   el.setPointerCapture(e.pointerId);let mexeu=false;const x0=e.clientX,y0=e.clientY;
   el.onpointermove=ev=>{if(!mexeu&&Math.hypot(ev.clientX-x0,ev.clientY-y0)<5)return;mexeu=true;const g=ed().pontoNoChao(ev.clientX,ev.clientY);if(g){l.x=+g.x.toFixed(3);l.z=+g.z.toFixed(3);}};
   el.onpointerup=()=>{el.onpointermove=null;if(!mexeu&&passeioEd!=null){pasAdd(l);return;}if(mexeu){gravarLugar(l);if(!V().livre(l.x,l.z))aviso('⚠️ Esse ponto fica em cima de um móvel ou parede: a pessoa vai para o lugar livre mais perto.');}};};}
 function ligarConv(el,en){el.onpointerdown=e=>{if(e.button!==0)return;e.preventDefault();e.stopPropagation();el.setPointerCapture(e.pointerId);let mexeu=false;const x0=e.clientX,y0=e.clientY;
   el.onpointermove=ev=>{if(!mexeu&&Math.hypot(ev.clientX-x0,ev.clientY-y0)<5)return;mexeu=true;const g=ed().pontoNoChao(ev.clientX,ev.clientY);if(g&&en[2]){en[2].x=+g.x.toFixed(3);en[2].z=+g.z.toFixed(3);}};
   el.onpointerup=()=>{el.onpointermove=null;if(mexeu){sujo();if(!V().livre(en[2].x,en[2].z))aviso('⚠️ Esse ponto fica em cima de um móvel ou parede: a pessoa vai para o lugar livre mais perto.');}};};}
 function mostraGiro(){if(!lugarSel)return;const gr=((Math.round(lugarSel.ang*180/Math.PI)%360)+360)%360,b=$('#hce-vd-graus'),r=$('#hce-vd-giro');if(b)b.textContent=gr+'°';if(r&&document.activeElement!==r)r.value=gr;}
 /* v34: quem pode usar cada ponto (lista vazia = todos que têm o tipo na rotina) */
 function candidatos(l){const t=l.tipo==='servidor_botao'?'servidor':l.tipo;return ed().npcsLista().map(n=>n.name).filter(n=>n!=='Diarista'&&(V().PERFIS[n]||[]).some(([d])=>{const x=d.split('@')[0].split(':')[0];return x===l.tipo||x===t||(t==='servidor'&&x==='servidor_botao');}));}
 function quemDe(l){const q=l._k!=null?V().FIXOS[l._k]?.quem:aj()[(l.nome||'')+'|'+l.tipo]?.quem;return Array.isArray(q)?q:[];}
 function trocaQuem(n){const l=lugarSel;if(!l)return;const c=candidatos(l);let q=quemDe(l).filter(x=>c.includes(x));if(n==='*')q=[];else if(!q.length)q=[n];else if(q.includes(n))q=q.filter(x=>x!==n);else q.push(n);
  if(q.length>=c.length)q=[];
  if(l._k!=null){const f=V().FIXOS[l._k];if(q.length)f.quem=q;else delete f.quem;}
  else{const k=(l.nome||'')+'|'+l.tipo,o={...(aj()[k]||{})};if(q.length)o.quem=q;else delete o.quem;aj()[k]=o;}
  l.quem=q.length?q:undefined;recalcular();desenharDir();sujo();aviso(q.length?'👥 Só '+q.map(mostra).join(', ')+' '+(q.length>1?'usam':'usa')+' este ponto.':'👥 Todos podem usar este ponto.');}
 function gravarLugar(l){const graus=l.ang==null?null:Math.round(l.ang*180/Math.PI);
  if(l._k!=null){const f=V().FIXOS[l._k];f.x=l.x;f.z=l.z;if(graus!=null)f.ang=graus;}
  else{const k=(l.nome||'')+'|'+l.tipo;aj()[k]={...(aj()[k]||{}),x:l.x,z:l.z,ang:graus};}
  sujo();}
 function criarLugar(t,g){const F=V().FIXOS;F.push({tipo:t,andar:V().andarAtual(),x:+g.x.toFixed(3),z:+g.z.toFixed(3),ang:0,id:'novo_'+t+'_'+(F.length+1)});
  recalcular();lugarSel=lugares.find(l=>l._k===F.length-1)||null;desenharDir();desenharRotina();sujo();aviso('📍 Lugar novo: '+tipoDe(t)[1]+'. Puxe a seta dourada para dizer para onde a pessoa olha.');}
 function apagarLugar(){const l=lugarSel;if(!l)return;if(l._k!=null)V().FIXOS[l._k].off=true;else aj()[(l.nome||'')+'|'+l.tipo]={off:true};
  lugarSel=null;recalcular();desenharDir();desenharRotina();sujo();aviso('🗑️ Lugar tirado. Ninguém vai mais lá.');}
 function acao(v){
  if(v==='soDela'){soDela=!soDela;desenharDir();}
  else if(v==='novo'){novoTipo=novoTipo?null:'escolher';pontoNovo=null;desenharDir();}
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
  if(novoTipo){h=`<div class="hce-tit">📍 Lugar novo</div><div class="hce-card"><div class="hce-sub">${novoTipo==='escolher'?(pontoNovo?'Lugar marcado. Escolha o tipo:':'1. Escolha o tipo:'):'2. Agora clique no chão do escritório.'}</div><div class="hce-chips">${Object.keys(V().TIPOS).filter(t=>t!=='colega').map(t=>`<button class="hce-chip ${novoTipo===t?'at':''}" data-nt="${t}">${tipoDe(t)[0]} ${esc(tipoDe(t)[1])}</button>`).join('')}</div><div class="hce-sub" style="margin-top:8px">💬 Conversar com alguém não é um lugar: na coluna da esquerda, escolha a pessoa, clique em <b>➕ Novo destino</b> e depois em <b>Conversar com</b>.</div></div>`;}
  else if(!lugarSel){h=`<div class="hce-tit">👆 Nenhum lugar escolhido</div><div class="hce-card"><div class="hce-vazio"><b>📍</b>Clique num pino do escritório<br>para ver o que a pessoa faz lá.</div></div>`;}
  else{const l=lugarSel,T=tipoAtual()||{},[ic,nm]=tipoDe(l.tipo),graus=l.ang==null?'—':((Math.round(l.ang*180/Math.PI)%360)+360)%360+'°';
   const cands=candidatos(l),qm=quemDe(l),livre=!qm.length;
   h=`<div class="hce-card"><div class="hce-tit">${ic} ${esc(nm)}</div><div class="hce-sub">${esc((l.nome||l.id||'ponto fixo').replace(/_/g,' '))} · olha para ${graus}${l.andar?' · 2º andar':' · térreo'}</div>
    <div class="hce-campo"><label>👥 Quem pode usar este ponto<b>${livre?'todos':'só '+qm.length}</b></label>
     <div class="hce-chips">${cands.map(n=>`<button class="hce-chip ${livre||qm.includes(n)?'at':''}" data-quem="${esc(n)}">${esc(mostra(n))}</button>`).join('')+(livre||!cands.length?'':'<button class="hce-chip" data-quem="*">↺ Todos</button>')||'<span class="hce-sub">Ninguém tem este tipo de lugar na rotina.</span>'}</div>
     <div class="hce-sub">${livre?'Todos acesos: quem tem '+esc(nm.toLowerCase())+' na rotina pode vir aqui. Clique num nome para deixar só essa pessoa; depois clique em outros para somar.':'Só os acesos vêm aqui; os outros vão a outro '+esc(nm.toLowerCase())+'.'} Para outra pessoa aparecer na lista, ponha ${esc(nm.toLowerCase())} nos destinos dela (à esquerda).</div></div>
    <div class="hce-campo"><label>🧍 Para onde ${ela(sel)} olha<b id="hce-vd-graus">${graus}</b></label><input type="range" id="hce-vd-giro" min="0" max="359" step="1" value="${l.ang==null?0:((Math.round(l.ang*180/Math.PI)%360)+360)%360}"></div>
    <div class="hce-linha"><button class="hce-bt cinza" data-d="girarM">↺ 15°</button><button class="hce-bt cinza" data-d="girarP">↻ 15°</button><button class="hce-bt verm" data-d="apagar">🗑️ Tirar</button></div>
    <div class="hce-sub">O boneco é ${esc(mostra(sel||''))} em pé no ponto: puxe a bolinha dourada ↻ ou use a barra.</div></div>`;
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
  box.querySelectorAll('[data-nt]').forEach(b=>b.onclick=()=>{const pn=pontoNovo;pontoNovo=null;if(pn&&pn.andar===V().andarAtual()){criarLugar(b.dataset.nt,pn.g);novoTipo=null;desenharDir();return;}novoTipo=b.dataset.nt;desenharDir();aviso('👆 Clique no chão onde a pessoa vai ficar em pé');});
  box.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>botaoDir(b.dataset.d));
  box.querySelectorAll('[data-quem]').forEach(b=>b.onclick=()=>trocaQuem(b.dataset.quem));
  box.querySelectorAll('[data-cl]').forEach(b=>b.onclick=()=>{const a=passoAtual();a.clip=b.dataset.cl;if(!a.nome||CLIPES.some(c=>c[2]===a.nome))a.nome=clipe(a.clip)[2];sujo();desenharDir();desenharRotina();});
  box.querySelectorAll('[data-mao]').forEach(b=>b.onclick=()=>{const a=passoAtual();a.objeto=b.dataset.mao||null;sujo();desenharDir();});
  box.querySelectorAll('[data-outro]').forEach(b=>b.onclick=()=>window.hceEscolherObjeto?.(id=>{passoAtual().objeto=id;sujo();desenharDir();}));
  const pn=$('#hce-vd-pnome');if(pn){pn.onkeydown=e=>e.stopPropagation();pn.oninput=()=>{passoAtual().nome=pn.value;desenharRotina();sujo();};}
  ligarFaixa('passo',(mn,mx)=>{const a=passoAtual();a.min=mn;a.max=mx;$('#hce-vd-tv').textContent=tempo(a);desenharRotina();sujo();});
  const vs=$('#hce-vd-som');if(vs)vs.onchange=()=>{const T=tipoAtual();if(vs.value)T.som=vs.value;else delete T.som;sujo();};
  const ve=$('#hce-vd-ef');if(ve)ve.onchange=()=>{const T=tipoAtual();if(ve.value)T.efeito=ve.value;else delete T.efeito;sujo();};
  ligarFaixa('esp',(mn,mx)=>{tipoAtual().espera=[mn,mx];sujo();});
  {const r=$('#hce-vd-giro');if(r){r.oninput=()=>{if(!lugarSel)return;lugarSel.ang=+r.value*Math.PI/180;mostraGiro();};r.onchange=()=>{if(lugarSel)gravarLugar(lugarSel);};}}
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
 function botaoDir(d){const A=acoesDe(tipoAtual(),!/^girar|^apagar$/.test(d));
  if(d==='girar'||d==='girarP'||d==='girarM'){const g=d==='girar'?90:d==='girarP'?15:-15;lugarSel.ang=(((lugarSel.ang??0)+g*Math.PI/180)%(Math.PI*2)+Math.PI*2)%(Math.PI*2);gravarLugar(lugarSel);}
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
   if(Array.isArray(d.fixos)){v.FIXOS.length=0;v.FIXOS.push(...d.fixos.filter(l=>l&&(v.TIPOS[l.tipo]||l.tipo==='colega')));}
   Object.assign(aj(),d.moveis||{});
  }catch(e){aviso('⚠️ Não consegui abrir a aba Vida salva; fiquei com a do jogo.');}}
})();
