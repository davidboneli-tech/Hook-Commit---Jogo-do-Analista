/* [computador parte 3] Aplicativos novos da área de trabalho, com tela própria dentro da janela.
   Registro: HC_APPS[id] = {nome, view, render(el)}. O ícone abre go(id); render() desenha no #content.
   Console SQL (esboço 07): banco "hookcommit" fictício e fixo + a tabela "projetos" da estação.
   Motor: o SQLite que já roda dentro do Python (executarLivre). O PGlite (PostgreSQL) fica para depois de 30/11. */
(()=>{
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const getL=(k,d)=>{try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v);}catch{return d;}};
 const setL=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));}catch{}};
 const toast2=m=>{try{toast(m);}catch{}};

 /* ---------- banco hookcommit (gerado sempre igual: mesma semente) ---------- */
 function rng(seed){let s=seed>>>0;return ()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
 const BANCO=(()=>{const r=rng(20261015),pega=a=>a[Math.floor(r()*a.length)];
  const cidades=['Campinas','Campinas','Campinas','Jundiaí','Jundiaí','Sorocaba','Sorocaba','Valinhos','Itu','Indaiatuba','Americana'];
  const tipos=['Padaria','Mercado','Farmácia','Papelaria','Pet Shop','Restaurante','Academia','Livraria','Oficina','Lanchonete','Floricultura','Ótica'];
  const nomes=['Sol','União','Central','Bom Preço','Estrela','Vitória','Primavera','São Jorge','Aurora','Boa Vista','do Bairro','Nova Era','Ipê','Jardim','Real','Esperança','Santa Clara','Rio Branco','Paraíso','Liberdade'];
  const segs=['Varejo','Varejo','Alimentação','Serviços','Saúde'];
  const clientes=[],usados=new Set();
  for(let i=1;clientes.length<58;i++){const nome=pega(tipos)+' '+pega(nomes);if(usados.has(nome))continue;usados.add(nome);
   const mes=1+Math.floor(r()*9),dia=1+Math.floor(r()*27);clientes.push([clientes.length+1,nome,pega(cidades),pega(segs),`2026-${String(mes).padStart(2,'0')}-${String(dia).padStart(2,'0')}`]);}
  const cats=[['Papelaria',['Caderno','Caneta azul','Resma A4','Grampeador','Pasta AZ','Post-it','Envelope','Etiqueta','Fita adesiva','Marca-texto'],4,60],
   ['Limpeza',['Detergente','Desinfetante','Pano multiuso','Saco de lixo','Álcool 70','Luva','Esponja','Sabão em pó'],3,45],
   ['Copa',['Café 500 g','Açúcar 1 kg','Copo descartável','Filtro de café','Chá','Adoçante','Guardanapo','Água 20 L'],4,30],
   ['Informática',['Mouse','Teclado','Cabo HDMI','Pen drive','Fone','Webcam','Hub USB','Mousepad','Carregador','Monitor 24"'],15,900],
   ['Embalagem',['Caixa P','Caixa M','Caixa G','Plástico bolha','Fita lacre','Saco kraft'],2,25]];
  const produtos=[];
  while(produtos.length<96){const [c,its,lo,hi]=pega(cats),it=pega(its),v=pega(['','','Plus','Eco','Pro','Mini','Max']);const nome=(it+' '+v).trim();
   if(produtos.some(p=>p[1]===nome))continue;produtos.push([produtos.length+1,nome,c,Math.round((lo+r()*(hi-lo))*100)/100]);}
  const vendas=[];
  for(let i=1;i<=312;i++){const cl=pega(clientes),pr=pega(produtos),q=1+Math.floor(r()*(pr[2]==='Informática'?3:20));
   const d=new Date(Date.UTC(2026,7,1)+Math.floor(r()*75)*86400000);const data=d.toISOString().slice(0,10);
   vendas.push([i,data,cl[0],cl[2],pr[0],q,Math.round(q*pr[3]*100)/100]);}
  return {
   vendas:{colunas:['id','data','cliente_id','cidade','produto_id','quantidade','valor'],linhas:vendas},
   clientes:{colunas:['id','nome','cidade','segmento','desde'],linhas:clientes},
   produtos:{colunas:['id','nome','categoria','preco'],linhas:produtos}};
 })();
 const csv=t=>t.colunas.join(',')+'\n'+t.linhas.map(l=>l.map(v=>typeof v==='string'&&/[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v).join(',')).join('\n')+'\n';
 function tabelasBanco(){const out={};for(const [n,t] of Object.entries(BANCO))out[n]=csv(t);
  try{if(typeof projetosCsv==='function')out.projetos=projetosCsv();}catch{}return out;}
 function colunasDe(n){if(BANCO[n])return BANCO[n].colunas;if(n==='projetos')return ['projeto','cliente','responsavel','prazo','status','valor'];return [];}
 function linhasDe(n){if(BANCO[n])return BANCO[n].linhas.length;if(n==='projetos'){try{return data.length;}catch{}}return 0;}
 /* tabelas que abrem com a história (ainda trancadas) */
 const TRANCADAS=[['ligacoes','abre mais adiante na história']];

 /* ---------- Console SQL ---------- */
 const SALVAS_K='hc-sql-salvas-v1',ATUAL_K='hc-sql-atual-v1';
 const EXEMPLOS=[{nome:'total_por_cidade.sql',sql:"SELECT cidade,\n       SUM(valor) AS total\nFROM vendas\nWHERE data >= '2026-09-01'\nGROUP BY cidade\nORDER BY total DESC;"},
  {nome:'clientes_novos.sql',sql:"SELECT nome, cidade, desde\nFROM clientes\nWHERE desde >= '2026-08-01'\nORDER BY desde;"}];
 let sqlAberto=null;   /* {nome, sql} */
 function salvas(){const s=getL(SALVAS_K,null);return Array.isArray(s)?s:EXEMPLOS.slice();}
 function renderSql(el){
  const atual=getL(ATUAL_K,null)||{nome:'consulta.sql',sql:"-- Escreva sua consulta e clique em Executar (ou Ctrl+Enter)\nSELECT *\nFROM vendas\nLIMIT 20;"};
  sqlAberto=atual;const abertas=new Set(getL('hc-sql-arvore-v1',['vendas']));
  const arvore=[...Object.keys(BANCO),'projetos'].map(n=>`<li><button type="button" class="hcs-tb ${abertas.has(n)?'ab':''}" data-hcs-tb="${n}"><i>▸</i>${n}<em>${linhasDe(n)}</em></button>
    <div class="hcs-cols">${colunasDe(n).map(c=>`<button type="button" data-hcs-col="${c}">${c}</button>`).join('<span>·</span>')}</div></li>`).join('')+
   TRANCADAS.map(([n,m])=>`<li><span class="hcs-tb tranc" title="${esc(m)}"><i>▸</i>${n} <b>🔒</b></span></li>`).join('');
  el.innerHTML=`<div class="hcs">
   <aside class="hcs-esq"><h4>Banco · hookcommit</h4><div class="hcs-pasta">📁 tabelas</div><ul class="hcs-arv">${arvore}</ul>
    <div class="hcs-salvas"><h4>Consultas salvas</h4><div class="hcs-lista"></div></div></aside>
   <section class="hcs-dir">
    <div class="hcs-cab"><input class="hcs-nome" value="${esc(atual.nome)}" spellcheck="false" aria-label="Nome da consulta"><span class="hcs-tag">SQL · SQLite</span>
     <div class="hcs-bts"><button type="button" class="hcs-bt cinza" data-hcs="salvar" title="Guardar em Consultas salvas">💾 Salvar</button><button type="button" class="hcs-bt verde" data-hcs="exec" title="Ctrl+Enter">▶ Executar</button></div></div>
    <div class="hcs-ed"><textarea id="hcs-sql" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Consulta SQL"></textarea></div>
    <div class="hcs-res"><div class="hcs-res-cab"><b>Resultado</b><span class="hcs-info">Clique em ▶ Executar para ver o resultado.</span></div><div class="hcs-tab"></div></div>
   </section></div>`;
  const ta=el.querySelector('#hcs-sql');ta.value=atual.sql;
  try{window.hcEditorDecorar?.(ta,'sql');}catch{}
  const nome=el.querySelector('.hcs-nome');
  const guardaAtual=()=>{sqlAberto={nome:nome.value.trim()||'consulta.sql',sql:ta.value};setL(ATUAL_K,sqlAberto);};
  ta.addEventListener('input',guardaAtual);nome.addEventListener('input',guardaAtual);
  ta.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();e.stopImmediatePropagation();executar();}},true);
  const pintaSalvas=()=>{el.querySelector('.hcs-lista').innerHTML=salvas().map((s,i)=>`<div class="hcs-sv"><button type="button" data-hcs-abre="${i}">${esc(s.nome)}</button><button type="button" class="x" data-hcs-apaga="${i}" title="Apagar">×</button></div>`).join('')||'<small>Nenhuma consulta salva.</small>';};
  pintaSalvas();
  async function executar(){const info=el.querySelector('.hcs-info'),tab=el.querySelector('.hcs-tab');guardaAtual();
   if(typeof executarLivre!=='function'){info.textContent='O motor ainda está carregando. Tente em instantes.';return;}
   info.textContent='Executando… (na primeira vez o motor leva alguns segundos para abrir)';tab.innerHTML='';const t0=performance.now();
   try{const r=await executarLivre('sql',ta.value,tabelasBanco());const t=r.result?.tabela,s=((performance.now()-t0)/1000).toFixed(2).replace('.',',');
    if(!t){info.textContent='Comando executado · '+s+' s';tab.innerHTML=r.stdout?`<pre>${esc(r.stdout)}</pre>`:'';return;}
    info.innerHTML=`${t.total} linha${t.total===1?'':'s'} · ${s} s${t.total>t.linhas.length?` · mostrando as ${t.linhas.length} primeiras`:''}`;
    const fmt=v=>v==null?'<i class="nulo">NULL</i>':typeof v==='number'?esc(Number.isInteger(v)?String(v):v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:4})):esc(v);
    tab.innerHTML=`<table><thead><tr>${t.colunas.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${t.linhas.map(l=>`<tr>${l.map(v=>`<td class="${typeof v==='number'?'num':''}">${fmt(v)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
   }catch(e){let msg=String(e?.message||e),dica='';try{msg=erroLimpo(msg,'sql');}catch{}
    try{const tb=(ta.value.match(/\bfrom\s+(\w+)/i)||[])[1]||'vendas';dica=dicaErro(e?.message||'', 'sql',{tabela:tb,colunas:colunasDe(tb).length?colunasDe(tb):colunasDe('vendas')});}catch{}
    info.textContent='Deu erro';tab.innerHTML=`<div class="hcs-erro"><b>${esc(msg)}</b>${dica?`<p>💡 ${esc(dica)}</p>`:''}</div>`;}}
  el.querySelector('.hcs').addEventListener('click',e=>{
   const b=e.target.closest('[data-hcs],[data-hcs-tb],[data-hcs-col],[data-hcs-abre],[data-hcs-apaga]');if(!b)return;
   if(b.dataset.hcs==='exec')return executar();
   if(b.dataset.hcs==='salvar'){guardaAtual();const l=salvas().filter(s=>s.nome!==sqlAberto.nome);l.unshift({...sqlAberto});setL(SALVAS_K,l.slice(0,30));pintaSalvas();toast2('Consulta salva: '+sqlAberto.nome);return;}
   if(b.dataset.hcsTb){const n=b.dataset.hcsTb;b.classList.toggle('ab');const ab=new Set(getL('hc-sql-arvore-v1',['vendas']));ab.has(n)?ab.delete(n):ab.add(n);setL('hc-sql-arvore-v1',[...ab]);
    if(e.detail===2||e.altKey){ta.value='SELECT *\nFROM '+n+'\nLIMIT 20;';ta.dispatchEvent(new Event('input',{bubbles:true}));}return;}
   if(b.dataset.hcsCol){const a=ta.selectionStart;ta.setRangeText(b.dataset.hcsCol,a,ta.selectionEnd,'end');ta.focus();ta.dispatchEvent(new Event('input',{bubbles:true}));return;}
   if(b.dataset.hcsAbre!=null){const s=salvas()[+b.dataset.hcsAbre];if(!s)return;nome.value=s.nome;ta.value=s.sql;ta.dispatchEvent(new Event('input',{bubbles:true}));return;}
   if(b.dataset.hcsApaga!=null){const l=salvas();l.splice(+b.dataset.hcsApaga,1);setL(SALVAS_K,l);pintaSalvas();return;}
  });
  el.querySelector('.hcs-tb')&&null;
  try{if(typeof pythonPreaquecer==='function')pythonPreaquecer();}catch{}
 }

 /* ---------- História: introdução breve do jogo (01_documentacao/v1.1.0/introducao_jogador_v1.md, pedido do David 26/11).
    Respeita a cronologia: não cita dona Cida, Sr. Otávio, a enchente nem os cadernos. ---------- */
 function renderHistoria(el){
  const logo=document.querySelector('.hc-workstation-logo')?.src||'';
  const nome=(()=>{try{return playerName();}catch{return 'Analista';}})();
  el.innerHTML=`<article class="hch">
   ${logo?`<img class="hch-logo" alt="Hook &amp; Commit" src="${logo}">`:''}
   <div class="hch-ano">desde 1987</div>
   <h1>Bem-vindo à Hook &amp; Commit</h1>
   <p>Tudo começou em 1987 com um homem, um galpão pequeno e uma kombi velha. O Sr. Arnaldo comprava alimentos em grande quantidade e revendia para os mercados e mercearias do bairro. Ele fazia a entrega pessoalmente e anotava cada pedido à mão.</p>
   <p>O negócio cresceu. A kombi virou frota, o galpão virou estoque, e a mercearia da esquina virou uma lista de centenas de clientes na região. Hoje a Hook &amp; Commit é um atacado de produtos alimentícios respeitado, com escritório próprio e uma equipe que cuida de compras, vendas, financeiro, estoque e entregas.</p>
   <p>Só que crescer tem um preço. Os pedidos chegam por telefone, pelo site e pelo WhatsApp. Os cadastros vêm cheios de erros, as planilhas não batem e as notas se repetem. Cada setor tem a sua versão da verdade, e ninguém tem tempo de juntar tudo.</p>
   <p class="hch-destaque">É aí que você entra, ${esc(nome)}.</p>
   <p>Você acaba de entrar para a equipe como <b>analista de dados júnior</b>. Seu trabalho é transformar essa bagunça em informação: limpar dados, responder às perguntas da equipe e ajudar a empresa a decidir com números, não com palpite. Você vai usar Python e SQL no dia a dia.</p>
   <p>Cada colega tem seu jeito, seus pedidos e, quem sabe, seus segredos. Faça um bom trabalho e você pode crescer junto com a empresa.</p>
   <p class="hch-fim">Seu primeiro dia começa agora.</p>
   <button type="button" class="hch-bt" data-hch-tarefas>Ver minhas tarefas →</button>
  </article>`;
  el.querySelector('[data-hch-tarefas]').addEventListener('click',()=>{try{window.hcDesk?.abrir('tasks');}catch{}});
  setL('hc-historia-lida-v1',true);
 }

 /* ---------- registro dos aplicativos e ligação com a estação ---------- */
 const HC_APPS={sql:{nome:'Console SQL',icone:'code',render:renderSql},historia:{nome:'História',icone:'book',render:renderHistoria}};
 window.HC_APPS=HC_APPS;
 try{for(const [k,a] of Object.entries(HC_APPS))if(!nav.some(x=>x[0]===k))nav.push([k,a.nome,a.icone]);}catch{}
 /* [trama v2] aba Equipe: o vínculo de cada pessoa (nome do nível, barra discreta, sem número) e os frutos já ganhos */
 const CORES_NIVEL=['#b5473a','#c9a33d','#8a8475','#5f8460','#336791','#8a5fb0'];
 function vinculosEquipe(){const c=document.getElementById('content');if(!c||c.querySelector('.hcvq'))return;
  let v=null;try{v=window.parent.document.getElementById('hc-integrated')?.hcCampaign?.vinculos?.();}catch{}if(!v)return;
  const lista=Object.entries(v).sort((a,b)=>b[1].idx-a[1].idx||a[1].nome_pessoa.localeCompare(b[1].nome_pessoa,'pt-BR'));
  const sec=document.createElement('section');sec.className='hcvq';
  sec.innerHTML=`<h2>Seus vínculos</h2><p class="hcvq-sub">Como cada pessoa se sente trabalhando com você. Vínculo bom dá dicas, histórias e algumas surpresas.</p>
   <div class="hcvq-grade">${lista.map(([id,x])=>`<div class="hcvq-p">${x.foto?`<img alt="" src="${x.foto}">`:`<span class="hcvq-sem">${esc(x.nome_pessoa[0]||'?')}</span>`}
    <div class="hcvq-txt"><b>${esc(x.nome_pessoa)}</b><span class="hcvq-niv" style="--c:${CORES_NIVEL[x.idx]}">${esc(x.nome)}</span>
    <div class="hcvq-barra" aria-label="Vínculo: ${esc(x.nome)}">${[0,1,2,3,4,5].map(i=>`<i class="${i<=x.idx?'on':''}" style="${i<=x.idx?`background:${CORES_NIVEL[x.idx]}`:''}"></i>`).join('')}</div>
    ${x.frutos.length?`<div class="hcvq-frutos">${x.frutos.map(f=>`<span>🎁 ${esc(f)}</span>`).join('')}</div>`:''}</div></div>`).join('')}</div>`;
  (c.querySelector('.view')||c).prepend(sec);}

 /* render() da estação só conhece as telas antigas: as novas desenham no #content */
 if(typeof render==='function'){const orig=render;window.render=function(){if(!HC_APPS[current]){const r=orig.apply(this,arguments);if(current==='team')try{vinculosEquipe();}catch(e){console.warn(e);}return r;}
  try{syncPlayerIdentity();}catch{}document.body.dataset.view=current;try{makeNav();}catch{}
  const cr=document.getElementById('crumb');if(cr)cr.textContent=HC_APPS[current].nome;
  try{window.hcTarefas?.esconder();}catch{}document.querySelectorAll('.hc-campaign-workspace').forEach(x=>x.hidden=true);const c=document.getElementById('content');c.hidden=false;c.innerHTML='<div class="view hc-app-view"></div>';HC_APPS[current].render(c.firstElementChild);};}
})();
