/* Editor separado do Hook & Commit — ✨ Claude dentro do editor (pacote 27/11/2026).
   Tira dúvidas e faz mudanças quando o David pede ("gira a impressora 90°", "põe a planta em X 3,5 Z 2", "aumenta a mesa da Helena").
   Usa a capacidade "sample" da página; as ações usam as mesmas funções do editor (Ctrl+Z desfaz). */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 let sample=null,hist=[],ocupado=false,aberto=false;

 function esperar(){const b=document.querySelector('.hce-topo .hce-bt.claude');if(!b||!ed()){setTimeout(esperar,800);return;}montar(b);}
 setTimeout(esperar,1500);
 async function montar(b){
  try{sample=window.claude?.use?await claude.use('sample'):null;}catch{sample=null;}
  b.disabled=false;b.title=sample?'Converse com o Claude: tire dúvidas ou peça mudanças':'O Claude só funciona com o editor aberto pelo link do claude.ai';
  const p=document.createElement('div');p.className='hce hce-claude';p.id='hce-claude';p.hidden=true;
  p.innerHTML=`<div class="hce-cl-topo"><b>✨ Claude</b><span class="hce-sub">pergunte ou peça uma mudança</span><button class="hce-bt cinza" data-c="fechar">✕</button></div>
   <div class="hce-cl-msgs" id="hce-cl-msgs"><div class="hce-cl-m cl">Oi, David! Posso explicar qualquer ferramenta ou mexer no escritório para você. Exemplos:<br>• "gira a impressora 90 graus"<br>• "põe a planta em X 3,5 e Z 2"<br>• "deixa a mesa selecionada com 1,40 m de largura"<br>• "como faço para a Patrícia ir mais ao arquivo?"<br>Tudo o que eu mudar dá para desfazer com Ctrl+Z.</div></div>
   <form class="hce-cl-form" id="hce-cl-form"><textarea id="hce-cl-t" rows="2" placeholder="Escreva aqui…"></textarea><button class="hce-bt claude" type="submit">Enviar</button></form>`;
  document.body.append(p);
  flutuar(p);
  b.addEventListener('click',()=>{aberto=!aberto;p.hidden=!aberto;if(aberto){p.hceAjeitar?.();$('#hce-cl-t').focus();}});
  p.querySelector('[data-c="fechar"]').onclick=()=>{aberto=false;p.hidden=true;};
  const t=$('#hce-cl-t');t.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();$('#hce-cl-form').requestSubmit();}});
  $('#hce-cl-form').addEventListener('submit',e=>{e.preventDefault();const v=t.value.trim();if(!v||ocupado)return;t.value='';perguntar(v);});
 }
 /* 04/12/2026, David: "essa caixa tem que ser flutuante para poder movê-la pela tela".
    Arraste pela faixa laranja; o canto de baixo à direita muda o tamanho; dois cliques na faixa voltam ao lugar de antes.
    O lugar fica guardado neste navegador. */
 function flutuar(p){
  const topo=p.querySelector('.hce-cl-topo'),CH='hce-claude-lugar';
  const ler=()=>{try{return JSON.parse(localStorage.getItem(CH)||'null');}catch{return null;}};
  const guardar=()=>{if(!p.style.left)return;const r=p.getBoundingClientRect();try{localStorage.setItem(CH,JSON.stringify({x:r.left,y:r.top,w:r.width,h:r.height}));}catch{}};
  function por(x,y,w,h){const W=innerWidth,H=innerHeight;w=Math.max(260,Math.min(w,W-8));h=Math.max(220,Math.min(h,H-8));
   x=Math.max(60-w,Math.min(x,W-60));y=Math.max(0,Math.min(y,H-44));   // a faixa laranja nunca some da tela
   Object.assign(p.style,{left:x+'px',top:y+'px',width:w+'px',height:h+'px',right:'auto',bottom:'auto'});}
  p.hceAjeitar=()=>{const s=ler();if(s)por(s.x,s.y,s.w,s.h);};
  p.hceAjeitar();
  topo.title='Arraste para mudar a caixa de lugar · dois cliques: volta ao lugar de antes';
  topo.addEventListener('pointerdown',e=>{if(e.button!==0||e.target.closest('button'))return;e.preventDefault();
   const r=p.getBoundingClientRect(),dx=e.clientX-r.left,dy=e.clientY-r.top;topo.setPointerCapture(e.pointerId);p.classList.add('arrastando');
   const mv=ev=>por(ev.clientX-dx,ev.clientY-dy,r.width,r.height);
   const up=()=>{topo.removeEventListener('pointermove',mv);topo.removeEventListener('pointerup',up);topo.removeEventListener('pointercancel',up);p.classList.remove('arrastando');guardar();};
   topo.addEventListener('pointermove',mv);topo.addEventListener('pointerup',up);topo.addEventListener('pointercancel',up);});
  topo.addEventListener('dblclick',e=>{if(e.target.closest('button'))return;['left','top','width','height','right','bottom'].forEach(k=>p.style[k]='');try{localStorage.removeItem(CH);}catch{}});
  let tm=0;new ResizeObserver(()=>{if(p.hidden||!p.style.left)return;clearTimeout(tm);tm=setTimeout(guardar,300);}).observe(p);
  p.addEventListener('pointerup',()=>{if(!p.style.left&&!p.hidden){const r=p.getBoundingClientRect();if(Math.abs(r.width-p.hceL0)>2||Math.abs(r.height-p.hceA0)>2){por(r.left,r.top,r.width,r.height);guardar();}}});
  p.addEventListener('pointerdown',()=>{const r=p.getBoundingClientRect();p.hceL0=r.width;p.hceA0=r.height;});
  addEventListener('resize',()=>{if(p.style.left){const r=p.getBoundingClientRect();por(r.left,r.top,r.width,r.height);}});
 }
 function msg(quem,txt){const box=$('#hce-cl-msgs'),d=document.createElement('div');d.className='hce-cl-m '+quem;d.textContent=txt;box.append(d);box.scrollTop=box.scrollHeight;return d;}

 /* ---------- ferramentas (o que o Claude pode fazer) ---------- */
 const andar=()=>ed().cF();
 const pecas=()=>(andar()?.pieces||[]).filter(p=>!p.deleted);
 const achar=n=>{const t=String(n||'').toLowerCase().trim();const l=pecas();return l.find(p=>(p.name||'').toLowerCase()===t)||l.find(p=>String(p.id)===t)||l.find(p=>(p.name||'').toLowerCase().includes(t));};
 const info=p=>({nome:p.name||String(p.id),id:p.id,x:+(p.cx+p.dx).toFixed(2),z:+(p.cz+p.dz).toFixed(2),y:+(p.y0+(p.dy||0)).toFixed(2),largura:+((p.b0[2]-p.b0[0])*(p.sx||1)).toFixed(2),profundidade:+((p.b0[3]-p.b0[1])*(p.sz||1)).toFixed(2),altura:+((p.y1-p.y0)*(p.sy||1)).toFixed(2),giro:Math.round(p.rot*90),travado:!!p.userLocked});
 function escolher(p){const E=ed();E.state.sel=p;E.state.multi?.clear?.();try{E.updateStudioUi?.();}catch{}try{E.focar?.(p.cx+p.dx,p.y0,p.cz+p.dz);}catch{}}
 const campo=(id,v)=>{const i=document.getElementById(id);if(i){i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}));}};
 const TOOLS=[
  {name:'listar_objetos',description:'Lista objetos do andar aberto no editor (nome, posição x/z/y em metros, medidas, giro). Use busca para filtrar pelo nome.',inputSchema:{type:'object',properties:{busca:{type:'string'}}},
   execute:({busca}={})=>{const t=(busca||'').toLowerCase();const l=pecas().filter(p=>p.name&&(!t||p.name.toLowerCase().includes(t))).slice(0,60).map(info);return {andar:andar()?.name==='superior'?'2º andar':'térreo',total:l.length,objetos:l};}},
  {name:'objeto_escolhido',description:'Mostra o objeto que está selecionado agora no editor.',inputSchema:{type:'object',properties:{}},execute:()=>{const p=ed().state.sel;return p&&!p.deleted?info(p):{nenhum:true};}},
  {name:'selecionar',description:'Seleciona um objeto pelo nome e aproxima a câmera.',inputSchema:{type:'object',properties:{nome:{type:'string'}},required:['nome']},
   execute:({nome})=>{const p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);return info(p);}},
  {name:'mover',description:'Move um objeto para a posição x,z (metros, no chão do andar). Respeita paredes e móveis.',inputSchema:{type:'object',properties:{nome:{type:'string'},x:{type:'number'},z:{type:'number'}},required:['nome','x','z']},
   execute:({nome,x,z})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);E.pushUndo?.(p);if(!E.tryMove(p,x-p.cx,z-p.cz)){E.state.undo.pop();throw new Error('sem espaço ali (parede ou móvel)');}E.changed(p);return info(p);}},
  {name:'girar',description:'Gira um objeto para um ângulo horizontal em graus (0 a 359).',inputSchema:{type:'object',properties:{nome:{type:'string'},graus:{type:'number'}},required:['nome','graus']},
   execute:({nome,graus})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);if(E.setRotationDegrees)E.setRotationDegrees(Math.round(graus));return info(p);}},
  {name:'medidas',description:'Muda largura, profundidade e/ou altura (metros) de um objeto.',inputSchema:{type:'object',properties:{nome:{type:'string'},largura:{type:'number'},profundidade:{type:'number'},altura:{type:'number'}},required:['nome']},
   execute:({nome,largura,profundidade,altura})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);const a=info(p);campo('hc-size-x',(largura??a.largura).toFixed(3));campo('hc-size-z',(profundidade??a.profundidade).toFixed(3));campo('hc-size-y',(altura??a.altura).toFixed(3));E.sizeSel();return info(p);}},
  {name:'altura_do_chao',description:'Põe o objeto a y metros do chão (ex.: quadro na parede, prateleira).',inputSchema:{type:'object',properties:{nome:{type:'string'},y:{type:'number'}},required:['nome','y']},
   execute:({nome,y})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);campo('hc-piece-y',(+y).toFixed(2));E.heightSel();return info(p);}},
  {name:'renomear',description:'Renomeia um objeto (snake_case em português).',inputSchema:{type:'object',properties:{nome:{type:'string'},novo:{type:'string'}},required:['nome','novo']},
   execute:({nome,novo})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);const n=window.hceNomeLivre?window.hceNomeLivre(novo,p):novo;campo('hc-piece-name',n);E.renameSel();return info(p);}},
  {name:'duplicar',description:'Faz uma cópia do objeto ao lado dele.',inputSchema:{type:'object',properties:{nome:{type:'string'}},required:['nome']},
   execute:({nome})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);E.copySel();const c=E.state.sel;return c?info(c):{ok:true};}},
  {name:'apagar',description:'Apaga um objeto (dá para desfazer com Ctrl+Z). Só use quando o David pedir claramente.',inputSchema:{type:'object',properties:{nome:{type:'string'}},required:['nome']},
   execute:({nome})=>{const E=ed(),p=achar(nome);if(!p)throw new Error('não achei '+nome);escolher(p);E.deleteSel();return {apagado:p.name||p.id};}},
  {name:'trocar_andar',description:'Abre o térreo (0) ou o 2º andar (1) no editor.',inputSchema:{type:'object',properties:{andar:{type:'number'}},required:['andar']},
   execute:({andar:a})=>{const sup=ed().cF()?.name==='superior';if(!!a!==sup)document.querySelector(`#hce-andar [data-andar="${a?1:0}"]`)?.click();return {ok:true};}},
  {name:'listar_equipe',description:'Lista os NPCs (personagens) com posição e andar.',inputSchema:{type:'object',properties:{}},
   execute:()=>ed().npcsLista().map(n=>({nome:n.name,x:+n.placement.x.toFixed(2),z:+n.placement.z.toFixed(2),direcao:Math.round((n.placement.angle||0)*180/Math.PI),andar:n.floor?'2º andar':'térreo'}))},
  {name:'posicionar_npc',description:'Muda a posição (x,z em metros) e a direção (graus) de um NPC.',inputSchema:{type:'object',properties:{nome:{type:'string'},x:{type:'number'},z:{type:'number'},direcao:{type:'number'}},required:['nome']},
   execute:({nome,x,z,direcao})=>{const s=document.getElementById('hc-npc-select');if(!s)throw new Error('painel da equipe indisponível');const o=[...s.options].find(o=>o.value===nome||o.textContent.toLowerCase().includes(String(nome).toLowerCase()));if(!o)throw new Error('não achei '+nome);
    s.value=o.value;s.dispatchEvent(new Event('change',{bubbles:true}));if(x!=null)campo('hc-npc-x',x);if(z!=null)campo('hc-npc-z',z);if(direcao!=null)campo('hc-npc-angle',direcao);document.getElementById('hc-npc-apply')?.click();return {ok:true,nome:o.value};}}];
 const SISTEMA=`Você é o Claude dentro do editor de cenário do jogo Hook & Commit (um escritório em 3D, dois andares). Quem fala com você é o David, dono do jogo, que não é programador. Responda sempre em português do Brasil, curto, direto e gentil.
Ferramentas do editor que você pode explicar: abas Cenário (catálogo à esquerda, painel do objeto à direita com Posição X/Y/Z, Girar e espelhar, Tamanho e altura, Duplicar e organizar, Objetos ocultos, Ajustes avançados com inclinação, Som, Luz e Movimento), Vida (pessoas, lugares no mapa, para onde cada um vai, rotina em passos, testar; o botão "🪑 <pessoa> na mesa" abre o lugar fixo da pessoa na mesa, a direção, a animação de quando está parada e o objeto na mão). Não existe mais aba Equipe nem rotas com pontos: quem faz as pessoas andarem é a Vida. Salvar = botão 💾 Salvar no topo. Ctrl+Z desfaz.
Medidas em metros; x e z são o chão, y é a altura. Giro em graus. Quando o David pedir uma mudança, use as ferramentas (primeiro ache o objeto com listar_objetos se não souber o nome exato) e depois diga em uma frase o que mudou. Não apague nada sem pedido claro. Nunca invente que fez algo que a ferramenta não confirmou.`;
 async function perguntar(txt){if(!sample){msg('cl','Eu só funciono com o editor aberto pelo link do claude.ai.');return;}
  ocupado=true;msg('eu',txt);hist.push({role:'user',content:txt});const d=msg('cl','…');
  try{const r=await sample([{role:'user',content:SISTEMA+'\n\n---\n'+contexto()},{role:'assistant',content:'Entendido.'},...hist.slice(-12)],{tools:TOOLS,modelTier:'default',cache:false,onText:({text})=>{d.textContent=text||'…';}});
   d.textContent=r.text||'Feito.';hist.push({role:'assistant',content:r.text||'Feito.'});}
  catch(e){d.textContent=e?.code==='not_granted'?'Você não liberou o Claude nesta página. Dá para liberar no menu de permissões do artifact.':e?.code==='rate_limited'?'Muitas perguntas seguidas: espere um pouquinho e tente de novo.':'Não consegui responder agora ('+(e?.code||e?.message||'erro')+').';}
  ocupado=false;}
 function contexto(){const E=ed(),p=E.state.sel;const modo=document.body.classList.contains('hce-m-vida')?'Vida':document.body.classList.contains('hce-m-equipe')?'Equipe':'Cenário';
  return `Agora: aba ${modo}, ${E.cF()?.name==='superior'?'2º andar':'térreo'}. Objeto selecionado: ${p&&!p.deleted?JSON.stringify(info(p)):'nenhum'}.`;}
})();
