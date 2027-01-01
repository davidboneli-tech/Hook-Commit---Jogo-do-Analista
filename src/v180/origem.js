 /* [1.8.0] De onde vieram os dados: abertura em texto, contada pelo Marcos. Abre sozinha na 1ª vez (Python ou SQL) e pelo botão. */
 const ORIGEM_K='hc-banco-origem-v1';
 function abrirOrigem(){
  let foto='';try{foto=window.parent.document.getElementById('hc-integrated')?.hcCampaign?.retrato?.('marcos','neutro')||'';}catch{}
  const nome=(()=>{try{return playerName();}catch{return 'Analista';}})(),n=k=>BANCO[k].linhas.length.toLocaleString('pt-BR');
  const total=LIMPO.vendas.linhas.reduce((s,v)=>s+Math.round(v[6]*100),0)/100;
  dialog('De onde vieram estes dados',`<section class="hcor">
   <div class="hcor-topo">${foto?`<img alt="" src="${foto}">`:''}<div><b>Marcos Vieira</b><small>TI e engenharia de dados</small></div></div>
   <p>${esc(nome)}, antes de você mexer aí, deixa eu te contar o que é isso.</p>
   <p>O sistema velho da empresa está com os dias contados. Ele trava na hora do almoço e só volta quando quer. Antes de desligar de vez, eu copiei o que dava: as vendas de janeiro a outubro de 2026, o cadastro dos clientes e a lista de produtos.</p>
   <p>O problema é como ele foi preenchido. Pedido por telefone, no balcão, no WhatsApp, cada um digitando do seu jeito e com alguém esperando na linha. Tem nome todo em maiúscula, telefone sem DDD, data de trás para a frente, cidade em branco e venda lançada duas vezes.</p>
   <p>Quando eu contei isso pro seu Arnaldo, ele ficou um tempo quieto. “Já perdi papel demais nesta vida, Marcos. Não me perde mais nada.” Então eu não apaguei nem arrumei nenhuma linha. Está tudo aí, do jeito que chegou.</p>
   <p>Alguém precisa pôr ordem nisso, e eu pensei em você. Pode mexer sem medo: o original está guardado comigo.</p>
   <h3>O que tem na base</h3>
   <ul><li><b>vendas</b> · ${n('vendas')} linhas. Cada linha é um produto vendido para um cliente.</li>
    <li><b>clientes</b> · ${n('clientes')} linhas. Nome, telefone, e-mail, cidade e tipo de loja.</li>
    <li><b>produtos</b> · ${n('produtos')} linhas. Nome, categoria e preço.</li></ul>
   <p>As tabelas se ligam pelo código: <code>cliente_id</code> é o <code>id</code> do cliente e <code>produto_id</code> é o <code>id</code> do produto.</p>
   <details><summary>Arrumei tudo. Como eu sei se deu certo?</summary><p>Sem as vendas repetidas e com os valores que faltam calculados (quantidade × preço), o faturamento dá <b>R$ ${total.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2})}</b> em ${LIMPO.vendas.linhas.length.toLocaleString('pt-BR')} vendas. O Painel BI, que abre no cargo pleno, mostra os dados já arrumados: seus números têm que bater com os dele.</p></details>
   <div class="dialog-actions"><button type="button" class="primary" data-hcor-fecha>Entendi</button></div></section>`);
  const d=document.getElementById('dialog');d.querySelector('[data-hcor-fecha]').onclick=()=>d.close();d.scrollTop=0;setL(ORIGEM_K,true);}
 document.addEventListener('click',e=>{if(e.target.closest?.('[data-banco-origem]'))abrirOrigem();});
 /* na 1ª vez: só com a tela livre aberta de verdade, fora do tour do computador e sem outra janela na frente */
 setInterval(()=>{if(getL(ORIGEM_K,false)||!getL('hc-tour-pc-v2',false)||document.getElementById('hct-tour')?.getClientRects().length||document.querySelector('dialog[open]'))return;
  const b=document.querySelector('[data-banco-origem]');if(!b||!b.getClientRects().length||innerWidth<200)return;
  try{if(window.frameElement&&!window.frameElement.getClientRects().length)return;}catch{}
  abrirOrigem();},900);

