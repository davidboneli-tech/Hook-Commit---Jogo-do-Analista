/* [computador parte 2] Editor de código no estilo VS Code.
   Não muda a lógica das tarefas: reorganiza a tela que a campanha desenha (section.hc-codigo) a cada renderWorkspace.
   - explorador com o arquivo de código e as tabelas da tarefa (com o número de linhas);
   - abas (código / tabela), botões Rodar e Entregar no alto;
   - números de linha e cores (um <pre> colorido por baixo do <textarea> transparente);
   - painel de SAÍDA escuro e barra de status azul. */
(()=>{
 const esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
 const PY=/(#[^\n]*)|("""[\s\S]*?"""|'''[\s\S]*?'''|[fFrRbB]?"(?:[^"\\\n]|\\.)*"?|[fFrRbB]?'(?:[^'\\\n]|\\.)*'?)|\b(\d+(?:\.\d+)?)\b|\b(def|return|if|elif|else|for|while|in|not|and|or|import|from|as|with|try|except|finally|class|lambda|pass|break|continue|is|yield|global|raise|del|assert)\b|\b(True|False|None|self)\b|\b([A-Za-z_]\w*)(?=\s*\()/g;
 const SQL=/(--[^\n]*)|('(?:[^'\n]|'')*'?)|\b(\d+(?:\.\d+)?)\b|\b(select|from|where|group|by|order|having|limit|offset|join|left|right|inner|outer|full|on|as|and|or|not|in|is|null|distinct|case|when|then|else|end|asc|desc|insert|into|values|update|set|delete|create|table|drop|alter|add|with|union|all|between|like|ilike|exists|primary|key|references|default|returning|cast|coalesce|over|partition)\b|()\b([A-Za-z_]\w*)(?=\s*\()/gi;
 function colorir(txt,lang){const re=lang==='sql'?SQL:PY;re.lastIndex=0;let out='',i=0,m;
  while((m=re.exec(txt))){if(m[0]===''){re.lastIndex++;continue;}out+=esc(txt.slice(i,m.index));const t=esc(m[0]);
   out+=m[1]?'<span class="hcv-c">'+t+'</span>':m[2]?'<span class="hcv-s">'+t+'</span>':m[3]?'<span class="hcv-n">'+t+'</span>':m[4]?'<span class="'+(lang==='sql'?'hcv-q':'hcv-k')+'">'+t+'</span>':m[5]?'<span class="hcv-b">'+t+'</span>':'<span class="hcv-f">'+t+'</span>';i=m.index+m[0].length;}
  return out+esc(txt.slice(i))+'\n';}
 /* troca um <textarea> por editor com números de linha e cores */
 function decorar(ta,lang,tab=true){
  if(!ta||ta.dataset.hcv)return null;ta.dataset.hcv='1';ta.setAttribute('wrap','off');
  const ed=document.createElement('div');ed.className='hcv-ed';ed.innerHTML='<div class="hcv-num"></div><div class="hcv-area"><pre aria-hidden="true"></pre></div>';
  ta.parentNode.insertBefore(ed,ta);ed.querySelector('.hcv-area').append(ta);
  const pre=ed.querySelector('pre'),num=ed.querySelector('.hcv-num');
  const pinta=()=>{pre.innerHTML=colorir(ta.value,lang);const n=ta.value.split('\n').length;num.textContent=Array.from({length:n},(_,k)=>k+1).join('\n');rola();};
  const rola=()=>{pre.scrollTop=ta.scrollTop;pre.scrollLeft=ta.scrollLeft;num.scrollTop=ta.scrollTop;};
  ta.addEventListener('input',pinta);ta.addEventListener('scroll',rola);
  ta.addEventListener('keydown',e=>{
   if(!tab)return;
   if(e.key==='Tab'&&!e.ctrlKey&&!e.altKey){e.preventDefault();const a=ta.selectionStart,b=ta.selectionEnd;ta.setRangeText('    ',a,b,'end');ta.dispatchEvent(new Event('input',{bubbles:true}));}
   else if(e.key==='Enter'&&!e.shiftKey&&!e.ctrlKey){const a=ta.selectionStart,linha=ta.value.slice(0,a).split('\n').pop(),rec=(linha.match(/^\s*/)||[''])[0]+(lang!=='sql'&&/:\s*$/.test(linha)?'    ':'');
    if(rec){e.preventDefault();ta.setRangeText('\n'+rec,a,ta.selectionEnd,'end');ta.dispatchEvent(new Event('input',{bubbles:true}));}}});
  pinta();return ed;}
 window.hcEditorDecorar=decorar;

 function tabelasDados(ws){const out=[],box=ws.querySelector('.hc-tarefa-dados');if(!box)return out;let nome=null;
  for(const el of box.children){if(el.tagName==='STRONG'){nome=el.textContent.replace(/^Tabela\s*/,'').trim();continue;}
   const tb=el.matches('table')?el:el.querySelector?.('table');if(tb&&nome){out.push({nome,tabela:tb,linhas:tb.querySelectorAll('tbody tr').length});nome=null;}}
  return out;}
 function montar(ws){
  const sec=ws.querySelector('section.hc-codigo');if(!sec||sec.dataset.hcv)return;sec.dataset.hcv='1';
  const ta=sec.querySelector('#hc-codigo-editor');if(!ta)return;
  const lang=/sql/i.test(ta.getAttribute('aria-label')||'')?'sql':'python',arq=lang==='sql'?'consulta.sql':'tarefa.py',ic=lang==='sql'?'🗄️':'🐍';
  const titulo=ws.querySelector('.hc-tarefa-cab h1')?.textContent||'Tarefa',dados=tabelasDados(ws);
  const v=document.createElement('div');v.className='hcv';
  v.innerHTML=`<nav class="hcv-ativ" aria-label="Atalhos do editor">
     <button type="button" data-hcv-act="exp" class="at" title="Arquivos da tarefa">📄</button><button type="button" data-hcv-act="pedido" title="Mostrar ou esconder o pedido">📋</button>
     <button type="button" data-hcv-act="rodar" title="Rodar (Ctrl+Enter)">▶</button><button type="button" data-hcv-act="dica" title="Pedir dica à Helena">💡</button></nav>
   <aside class="hcv-exp"><h4>Explorador · ${esc(titulo)}</h4>
    <button type="button" class="hcv-arq at" data-hcv-ver="codigo"><i>${ic}</i>${arq}</button>
    ${dados.map((d,k)=>`<button type="button" class="hcv-arq" data-hcv-ver="t${k}"><i>📄</i>${esc(d.nome.replace(/\s*\(.*\)\s*$/,''))}.csv<em>${d.linhas}</em></button>`).join('')}
    <div class="hcv-dica"><b>💡 Dica da Helena</b><span class="hcv-dica-txt">Travou? A Helena dá uma pista sem entregar a resposta.</span></div></aside>
   <div class="hcv-dir"><div class="hcv-abas"><button type="button" class="hcv-aba at" data-hcv-ver="codigo">${ic} ${arq}</button>${dados.map((d,k)=>`<button type="button" class="hcv-aba" data-hcv-ver="t${k}">📄 ${esc(d.nome)}</button>`).join('')}<div class="hcv-acoes"></div></div>
    <div class="hcv-corpo"></div>${dados.map((d,k)=>`<div class="hcv-tab" data-hcv-tab="t${k}"></div>`).join('')}
    <div class="hcv-painel"><div class="hcv-painel-abas"><button type="button" class="at" data-hcv-p="saida">SAÍDA</button><button type="button" data-hcv-p="tabela">TABELA</button><button type="button" data-hcv-p="prob">PROBLEMAS <span class="hcv-np">0</span></button></div>
     <div class="hcv-pane" data-hcv-pane="saida"></div><div class="hcv-pane" data-hcv-pane="tabela" hidden></div><div class="hcv-pane" data-hcv-pane="prob" hidden></div></div></div>
   <div class="hcv-status"><span>${lang==='sql'?'SQL':'Python 3'}</span><span class="hcv-st"></span><span>Ctrl+Enter roda · ${esc(titulo)}</span></div>`;
  /* faixa do pedido (compacta) no alto; o editor ocupa o resto da janela */
  const faixa=document.createElement('div');faixa.className='hcv-faixa';
  for(const el of [ws.querySelector('.hc-tarefa-pedido'),ws.querySelector('.hc-ex-modelo')])if(el)faixa.append(el);
  const helena=ws.querySelector('.hc-ex-helena');if(helena){v.querySelector('.hcv-dica-txt').textContent=helena.textContent.replace(/^\W*Helena:\s*/,'');helena.remove();}
  const grade=sec.closest('.hc-tarefa-grade');const ancora=grade||sec;ancora.parentNode.insertBefore(faixa,ancora);ancora.parentNode.insertBefore(v,ancora);if(grade)grade.style.display='none';
  const ed=decorar(ta,lang);v.querySelector('.hcv-corpo').append(ed);
  dados.forEach((d,k)=>{v.querySelector(`[data-hcv-tab="t${k}"]`).append(d.tabela.cloneNode(true));const h=document.createElement('div');h.className='hcv-tnome';h.textContent=d.nome+' · '+d.linhas+' linhas';v.querySelector('[data-hcv-pane="tabela"]').append(h,d.tabela.cloneNode(true));});
  if(!dados.length)v.querySelector('[data-hcv-pane="tabela"]').innerHTML='<p class="hcv-vazio">Esta tarefa não tem tabela: os dados estão no próprio código.</p>';
  const res=sec.querySelector('#hc-codigo-resultado');if(res){res.classList.add('hcv-saida');v.querySelector('[data-hcv-pane="saida"]').append(res);}
  const interp=ws.querySelector('.hc-ex-interp');if(interp)v.querySelector('[data-hcv-pane="saida"]').append(interp);
  /* conferência da entrega (section role=status) vai para PROBLEMAS */
  const prob=v.querySelector('[data-hcv-pane="prob"]'),rev=[...ws.querySelectorAll(':scope > section[role="status"]')].pop();
  if(rev){prob.append(rev);const n=[...rev.querySelectorAll('p')].filter(p=>!/^\s*✓/.test(p.textContent)).length;v.querySelector('.hcv-np').textContent=n;}
  else prob.innerHTML='<p class="hcv-vazio">Nada por aqui. Depois de Entregar, a conferência aparece nesta aba.</p>';
  const st=sec.querySelector('#hc-codigo-status');if(st)v.querySelector('.hcv-st').append(st);
  const acoes=v.querySelector('.hcv-acoes'),run=sec.querySelector('[data-camp="code-run"]');if(run){run.textContent='▶ Rodar';acoes.append(run);}
  const ent=ws.querySelector('.hc-campaign-toolbar [data-camp="ex-entregar"]');if(ent)acoes.append(ent);
  const help=ws.querySelector('.hc-campaign-toolbar [data-camp="help"]');if(help){help.textContent='Pedir dica à Helena';v.querySelector('.hcv-dica').append(help);}
  for(const tb of ws.querySelectorAll('.hc-campaign-toolbar'))if(!tb.querySelector('button')&&!tb.closest('.hcv'))tb.style.display='none';
  sec.style.display='none';v.append(sec);   /* a seção original fica guardada (escondida) dentro do editor */
  ws.classList.add('hcv-modo');
  const painel=k=>{v.querySelectorAll('[data-hcv-p]').forEach(b=>b.classList.toggle('at',b.dataset.hcvP===k));v.querySelectorAll('[data-hcv-pane]').forEach(x=>x.hidden=x.dataset.hcvPane!==k);};
  if(rev)painel('prob');
  v.addEventListener('click',e=>{
   const p=e.target.closest('[data-hcv-p]');if(p)return painel(p.dataset.hcvP);
   const a=e.target.closest('[data-hcv-act]');if(a){const k=a.dataset.hcvAct;
    if(k==='exp'){v.classList.toggle('sem-exp');a.classList.toggle('at');}
    else if(k==='pedido'){faixa.classList.toggle('fechada');a.classList.toggle('at',!faixa.classList.contains('fechada'));}
    else if(k==='rodar')run?.click();else if(k==='dica')help?.click();return;}
   const b=e.target.closest('[data-hcv-ver]');if(!b)return;const k=b.dataset.hcvVer;
   v.classList.toggle('ver-tab',k!=='codigo');v.querySelectorAll('[data-hcv-ver]').forEach(x=>x.classList.toggle('at',x.dataset.hcvVer===k));
   v.querySelectorAll('.hcv-tab').forEach(x=>x.style.display=x.dataset.hcvTab===k?'block':'');if(k==='codigo')ta.focus();});
  v.querySelector('[data-hcv-act="pedido"]').classList.add('at');
  run?.addEventListener('click',()=>painel('saida'));
  ta.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();e.stopImmediatePropagation();run?.click();}},true);
  const jb=document.querySelector('#hcd-jbar small');if(jb)jb.textContent='· '+titulo;
 }
 /* a campanha redesenha o painel inteiro (innerHTML) a cada ação: refaz o editor sempre que isso acontece */
 function vigiar(){const ws=document.querySelector('.hc-campaign-workspace');if(!ws){setTimeout(vigiar,500);return;}
  new MutationObserver(()=>{if(!ws.querySelector('.hcv'))ws.classList.remove('hcv-modo');montar(ws);}).observe(ws,{childList:true});montar(ws);}
 vigiar();
 /* tela "Analisar" antiga da estação (varejo): ganha os números de linha e as cores */
 new MutationObserver(()=>{decorar(document.getElementById('retail-editor'),'python',false);decorar(document.getElementById('editor'),'python',false);}).observe(document.getElementById('content')||document.body,{childList:true});
})();
