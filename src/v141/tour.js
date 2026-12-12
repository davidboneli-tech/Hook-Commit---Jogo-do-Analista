/* [1.4.0] Tour do computador com a Renata (na 1ª vez que o jogador senta) + dicas de 1ª vez (Python, SQL, HookZap).
   Roda dentro da estação, depois do desk.js. Rever: Manual → "Rever o tour".
   Guardado no navegador: hc-tour-pc-v1 (tour visto) e hc-dica-<app>-v1 (dica vista). */
(()=>{
 const raiz=()=>{try{return window.parent.document.getElementById('hc-integrated');}catch{return null;}};
 const camp=()=>raiz()?.hcCampaign||null;
 const getL=(k,d)=>{try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v);}catch{return d;}};
 const setL=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));}catch{}};
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const nome=()=>{try{return camp()?.jogadorNome?.()||'';}catch{return '';}};
 const foto=(e)=>{try{return camp()?.retrato?.('renata',e)||'';}catch{return '';}};
 const txt=s=>esc(s).replace(/\{nome\}/g,esc(nome()||'você')).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
 const ic=k=>`.hcd-ic[data-hcd-app="${k}"]`;

 /* passos: alvo (seletores), fala, clique (o jogador abre o app), depois (fala com o app aberto) */
 const PASSOS=[
  {alvo:[],exp:'sorrindo',fala:'Oi, **{nome}**! Essa é a sua estação de trabalho. Eu sei que de primeira parece muita coisa, mas sem pressa: em dois minutinhos eu te mostro onde fica cada coisa e para que serve.\n\nSe preferir descobrir por conta própria, pode pular. Dá para rever este tour quando quiser, no **Manual**.',botao:'Vamos lá ▶'},
  {alvo:['#hcd-agora'],fala:'Comece sempre por aqui. Este quadro mostra a tarefa da vez, quem pediu e o que fazer. Perdeu o fio da meada? Olhe para ele. O botão amarelo te leva direto para onde você parou.'},
  {alvo:[ic('tasks')],clique:'tasks',fala:'Aqui ficam todos os pedidos que a equipe te passa: quem pediu, até quando e quanto vale. O **número vermelho** mostra o que ainda está esperando por você.\n\nClica em **Tarefas** para abrir.',
   depois:'Isso! Cada tarefa explica o que precisa ser feito e quais arquivos usar. Quando terminar, é aqui mesmo que você entrega. Vou fechar a janela para a gente continuar.'},
  {alvo:[ic('hookzap')],clique:'hookzap',fala:'O **HookZap** é o nosso chat. O pessoal manda pedido, pergunta, novidade… de tudo um pouco. Você escolhe como responder: com cuidado, com curiosidade, com bom humor ou atravessado.\n\nE presta atenção: cada pessoa lembra do jeito que você falou com ela. Abre aí.',
   depois:'Aqui ficam as conversas, cada pessoa com o seu retrato. Depois, para voltar à área de trabalho, é só clicar em **Início**, na barra de baixo, ou no ✕ da janela. Agora clica em Continuar, que eu fecho para você.'},
  {alvo:[ic('inbox'),ic('files')],fala:'Pedido rápido chega pelo HookZap. Projeto maior, com prazo e anexo, chega por **E-mail**.\n\nOs anexos e as bases de dados ficam em **Arquivos**: planilhas, .csv, consultas salvas. Se uma tarefa disser "use o arquivo tal", é lá que você acha.'},
  {alvo:[ic('analysis'),ic('sql')],fala:'É aqui que o trabalho de analista acontece de verdade. No **Editor Python** você trata e organiza os dados. No **Console SQL** você faz perguntas ao banco da empresa.\n\nNão precisa saber tudo hoje: cada tarefa dá uma dica de por onde começar, e o Manual tem exemplos prontos.'},
  {alvo:[ic('team'),ic('notas'),ic('log')],fala:'Em **Equipe** você vê como anda a sua relação com cada pessoa. **Notas** é o seu caderno: anote o que achar importante, ou estranho.\n\nE o **Visualizar log** mostra o registro das máquinas do escritório. Às vezes os números contam coisas que as pessoas não contam.'},
  {alvo:[ic('bi')],fala:'Esse aqui ainda está trancado. O **Painel BI** abre quando você virar analista pleno. Entregando bem e se dando bem com o pessoal, você chega lá mais rápido do que imagina.'},
  {alvo:['#hcd-barra'],exp:'sorrindo',fala:'Aqui embaixo: o relógio mostra a hora e o dia do expediente. **Salvar** guarda o seu progresso. **Levantar da mesa** te leva de volta ao escritório, para tomar um café, conversar ou resolver algo pessoalmente.\n\nQualquer dúvida, o **Manual** está sempre aqui. Bom trabalho, {nome}!',botao:'Começar ✓'}];

 let ativo=null;   /* {i, fase:'fala'|'depois'} */
 const camada=document.createElement('div');camada.id='hct-tour';camada.hidden=true;
 camada.innerHTML='<svg class="hct-veu" width="100%" height="100%"><path fill-rule="evenodd"/></svg><div class="hct-aneis"></div><div class="hct-caixa"><img class="hct-foto" alt=""><div class="hct-bal"><div class="hct-quem">Renata · Recursos Humanos</div><div class="hct-fala"></div><div class="hct-pe"><div class="hct-dots"></div><span class="hct-esp" hidden></span><button type="button" class="hct-b2" data-hct="pular">Pular tour</button><button type="button" class="hct-b3" data-hct="voltar">◀ Voltar</button><button type="button" class="hct-b1" data-hct="prox">Próximo ▶</button></div></div></div>';
 document.body.append(camada);
 const $=s=>camada.querySelector(s);

 /* ícones vizinhos viram um destaque só (sem anéis encavalados) */
 const juntar=rs=>{rs=rs.map(r=>({left:r.left,top:r.top,right:r.right,bottom:r.bottom}));let mudou=true;
  while(mudou){mudou=false;for(let a=0;a<rs.length&&!mudou;a++)for(let b=a+1;b<rs.length;b++){const A=rs[a],B=rs[b];
   if(A.left-18<B.right&&B.left-18<A.right&&A.top-18<B.bottom&&B.top-18<A.bottom){rs[a]={left:Math.min(A.left,B.left),top:Math.min(A.top,B.top),right:Math.max(A.right,B.right),bottom:Math.max(A.bottom,B.bottom)};rs.splice(b,1);mudou=true;break;}}}
  return rs.map(r=>({...r,width:r.right-r.left,height:r.bottom-r.top}));};
 const caixas=sels=>juntar(sels.flatMap(s=>[...document.querySelectorAll(s)]).filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect()));
 const ret=(r,p=8,rr=18)=>{const x=r.left-p,y=r.top-p,w=r.width+2*p,h=r.height+2*p,k=Math.min(rr,w/2,h/2);
  return `M${x+k},${y}H${x+w-k}Q${x+w},${y} ${x+w},${y+k}V${y+h-k}Q${x+w},${y+h} ${x+w-k},${y+h}H${x+k}Q${x},${y+h} ${x},${y+h-k}V${y+k}Q${x},${y} ${x+k},${y}Z`;};

 /* [1.4.1] o computador público tem zoom (cabe na tela): o tour se desenha em pixels da tela, com o zoom desfeito */
 const zoomTela=()=>parseFloat(getComputedStyle(document.documentElement).zoom)||1;
 function desenhar(){
  if(!ativo)return;camada.style.zoom=String(1/zoomTela());const P=PASSOS[ativo.i],W=innerWidth,H=innerHeight;
  const alvo=ativo.fase==='depois'?['main.main']:P.alvo;const rs=caixas(alvo);
  $('.hct-veu path').setAttribute('d',`M0,0H${W}V${H}H0Z `+rs.map(r=>ret(r)).join(' '));
  $('.hct-aneis').innerHTML=ativo.fase==='depois'?'':rs.map(r=>`<i style="left:${r.left-8}px;top:${r.top-8}px;width:${r.width+16}px;height:${r.height+16}px"></i>`).join('');
  /* a caixa da Renata: no meio (sem alvo), ao lado do alvo, ou embaixo da janela aberta */
  const cx=$('.hct-caixa');cx.className='hct-caixa';cx.style.cssText='';
  const bw=Math.min(620,W-60);
  /* [1.4.1] mede a altura já com a largura certa (antes media com a largura do passo anterior e a caixa caía em cima da barra) */
  if(!rs.length)cx.classList.add('meio');cx.style.width=(rs.length?bw+130:bw+150)+'px';const bh=cx.offsetHeight||260;
  if(!rs.length){cx.style.left=(W-bw-150)/2+'px';cx.style.top=Math.max(20,(H-bh)/2-30)+'px';return;}
  if(ativo.fase==='depois'){cx.style.left=Math.max(20,(W-bw-130)/2)+'px';cx.style.bottom='96px';cx.classList.add('baixo');return;}
  const u={l:Math.min(...rs.map(r=>r.left)),t:Math.min(...rs.map(r=>r.top)),r:Math.max(...rs.map(r=>r.right)),b:Math.max(...rs.map(r=>r.bottom))};
  if(u.b>H-120){cx.style.left=Math.max(20,(W-bw-130)/2-60)+'px';cx.style.top=Math.max(20,u.t-bh-30)+'px';return;}   /* barra de baixo: acima, no meio (relógio e botões à vista) */
  let x=u.r+34;if(x+bw+130>W-20)x=Math.max(20,u.l-bw-164);
  cx.style.left=x+'px';cx.style.top=Math.max(20,Math.min(H-bh-90,(u.t+u.b)/2-bh/2))+'px';
 }
 function pintar(){
  const P=PASSOS[ativo.i],d=ativo.fase==='depois';
  const f=foto(P.exp||'neutro');$('.hct-foto').src=f;$('.hct-foto').hidden=!f;
  $('.hct-quem').textContent='Renata · '+(ativo.i===0?'Recursos Humanos':(ativo.i+1)+' de '+PASSOS.length);
  $('.hct-fala').innerHTML=txt(d?P.depois:P.fala).replace(/\n\n/g,'<br><br>');
  $('.hct-dots').innerHTML=PASSOS.map((_,k)=>`<i class="${k===ativo.i?'on':k<ativo.i?'ok':''}"></i>`).join('');
  const espera=P.clique&&!d;
  $('.hct-esp').hidden=!espera;$('.hct-esp').textContent=espera?'👆 Clique em '+(P.clique==='tasks'?'Tarefas':'HookZap')+'…':'';
  $('[data-hct="prox"]').hidden=espera;$('[data-hct="prox"]').textContent=P.botao||(d?'Continuar ▶':'Próximo ▶');
  $('[data-hct="voltar"]').hidden=ativo.i===0||espera||d;
  $('[data-hct="pular"]').hidden=ativo.i===PASSOS.length-1;
  requestAnimationFrame(()=>{desenhar();requestAnimationFrame(desenhar);});
 }
 function ir(i,fase='fala'){ativo={i,fase};if(fase==='fala'&&document.body.classList.contains('hcd-janela'))window.hcDesk?.fechar();pintar();}
 function abrirTour(){if(ativo)return;try{window.hcDesk?.fechar();}catch{}camada.hidden=false;document.body.classList.add('hct-on');ir(0);}
 function fim(){ativo=null;camada.hidden=true;document.body.classList.remove('hct-on');setL('hc-tour-pc-v1',true);
  try{if(camp()?.get?.().onboarding==='tutorial')go('tasks');}catch{}}
 camada.addEventListener('click',e=>{const b=e.target.closest('[data-hct]');if(!b)return;const a=b.dataset.hct;
  if(a==='pular')return fim();
  if(a==='voltar')return ir(Math.max(0,ativo.i-1));
  if(a==='prox'){if(ativo.i>=PASSOS.length-1)return fim();return ir(ativo.i+1);}});
 /* durante o tour: só passa o clique pedido (e os botões da Renata) */
 window.addEventListener('click',e=>{if(!ativo)return;if(e.target.closest('#hct-tour .hct-caixa'))return;
  const P=PASSOS[ativo.i];
  if(P.clique&&ativo.fase==='fala'&&e.target.closest(ic(P.clique))){setTimeout(()=>{if(ativo?.i===PASSOS.indexOf(P)){ativo.fase='depois';pintar();}},450);return;}
  e.preventDefault();e.stopPropagation();},true);
 window.addEventListener('keydown',e=>{if(!ativo)return;if(e.key==='Escape'){e.preventDefault();e.stopPropagation();}},true);
 addEventListener('resize',()=>desenhar());

 /* começa sozinho na 1ª vez que o computador aparece na tela */
 const visivel=()=>{try{const f=window.frameElement;return !f||f.getClientRects().length>0&&innerWidth>200;}catch{return true;}};
 const vigia=setInterval(()=>{if(getL('hc-tour-pc-v1',false)){clearInterval(vigia);return;}if(visivel()&&document.getElementById('hc-desk')){clearInterval(vigia);setTimeout(abrirTour,900);}},700);

 /* ---------- dicas de 1ª vez ---------- */
 const DICAS={
  analysis:{tit:'Primeira vez no Python?',txt:'Escreva o código aqui e clique em **▶ Rodar** (ou Ctrl+Enter). O resultado aparece embaixo. Deu erro? Sem susto: a última linha da mensagem diz o que aconteceu e em que linha olhar.',alvo:'[data-camp="code-run"],[data-hcv-act="rodar"]'},
  sql:{tit:'Primeira vez no SQL?',txt:'Escreva a consulta e clique em **▶ Executar** (ou Ctrl+Enter). Uma boa forma de começar é conhecer a tabela antes: `SELECT * FROM vendas LIMIT 10;`',alvo:'button'},
  hookzap:{tit:'Respondendo no HookZap',txt:'Escolha a resposta clicando nela ou pelas teclas **1 a 4**. Cada jeito de responder fica na memória de quem ouviu.',alvo:null}};
 const dica=document.createElement('div');dica.id='hct-dica';dica.hidden=true;document.body.append(dica);
 function mostrarDica(v){const D=DICAS[v];if(!D||ativo||getL('hc-dica-'+v+'-v1',false))return;
  let alvo=null;if(D.alvo){alvo=[...document.querySelectorAll('main.main '+D.alvo.split(',').join(',main.main '))].find(e=>e.getClientRects().length&&(v!=='sql'||/Executar/.test(e.textContent)));}
  const f=foto('neutro');
  dica.innerHTML=`${f?`<img alt="" src="${f}">`:''}<div><b class="hct-dt">${esc(D.tit)}</b><div>${txt(D.txt).replace(/`([^`]+)`/g,'<code>$1</code>')}</div><div class="hct-dp"><button type="button" class="hct-b1">Entendi</button></div></div>`;
  dica.hidden=false;dica.style.cssText='';dica.style.zoom=String(1/zoomTela());
  const W=innerWidth;if(alvo){const r=alvo.getBoundingClientRect();dica.style.top=(r.bottom+14)+'px';dica.style.left=Math.max(16,Math.min(W-456,r.right-440))+'px';dica.classList.add('seta');}
  else{dica.style.top='86px';dica.style.right='5vw';dica.classList.remove('seta');}
  dica.querySelector('button').onclick=()=>{dica.hidden=true;setL('hc-dica-'+v+'-v1',true);};}
 if(typeof go==='function'){const orig=window.go;window.go=function(v){const r=orig.apply(this,arguments);try{dica.hidden=true;if(v!=='manual')document.getElementById('hct-rever')?.remove();if(DICAS[v])setTimeout(()=>{if(typeof current==='undefined'||current===v)mostrarDica(v);},700);if(v==='manual')setTimeout(botaoManual,300);}catch{}return r;};}

 /* ---------- Manual: rever o tour ---------- */
 function botaoManual(){const m=document.querySelector('main.main');if(!m||m.querySelector('#hct-rever'))return;
  const b=document.createElement('button');b.type='button';b.id='hct-rever';b.innerHTML='<span>🧭 <b>Rever o tour do computador</b></span><small>A Renata mostra de novo para que serve cada ícone.</small>';
  b.onclick=()=>{window.hcDesk?.fechar();setTimeout(abrirTour,200);};
  const j=m.querySelector('#hcd-jbar');if(j)j.after(b);else m.prepend(b);}
 window.hcTour={abrir:abrirTour,reset:()=>{setL('hc-tour-pc-v1',false);for(const k in DICAS)setL('hc-dica-'+k+'-v1',false);}};
})();
