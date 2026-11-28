
/* ===== [1.4.0] PROMOÇÃO COMO ACONTECIMENTO =====
   Aprovado o projeto final (ex51 → pleno, pl51 → sênior): a Renata chama no HookZap; "O que fazer agora" e o painel lateral
   levam até ela; na conversa vêm os números do jogador, as falas do projeto (Helena, Eduardo, Renata) e 4 respostas com jeito.
   Depois: palmas de quem está perto (vínculo baixo não aplaude), o cargo novo, a roupa nova no corpo 3D e o carrossel
   com o jogador girando de perto. O pedido fica guardado em state.flags.promo (sobrevive a recarregar a página). */
function hcPromoChamar(proj){
 transaction(()=>{(state.flags??={}).promo={proj:proj.id,nivel:(proj.promove||'pleno')};(state.zapAvisos??=[]).push({contato:'renata',texto:'{jogador}, pode passar na minha sala antes de ir embora? Coisa rápida. 🙂'.replaceAll('{jogador}',name())});});
 try{entregarAvisosZap();}catch{}
 setTimeout(()=>{toast('📩 Renata, no HookZap: "Pode passar na minha sala antes de ir embora?"');refreshRail();},900);
}
function hcPromoIr(){const p=state.flags?.promo;if(!p)return;const proj=missionById.get(p.proj);if(!proj)return;travelTo('renata',()=>hcPromoConversa(proj));}
function hcPromoNumeros(){
 const ids=Object.keys(state.missions||{}).filter(id=>state.missions[id]?.approved&&missionById.get(id)&&!missionById.get(id).etapas);
 const prim=ids.filter(id=>(Number(state.missions[id].attempts)||0)<=1).length;
 const lg={sql:0,python:0};for(const id of ids){const l=missionById.get(id)?.linguagem;if(l in lg)lg[l]++;}
 const forte=lg.sql>lg.python?'SQL':'Python';
 const confia=Object.keys(NPC_KEYS).filter(id=>id!=='renata'&&(Number(state.afinidade?.[id])||0)>0).sort((a,b)=>(state.afinidade[b]||0)-(state.afinidade[a]||0)).slice(0,3);
 return {n:ids.length,prim,forte,confia};
}
function hcPromoConversa(proj){
 const nivel=(proj.promove||'pleno'),k=hcPromoNumeros(),nomes=k.confia.map(id=>actorName(id).split(' ')[0]);
 const lista=nomes.length>1?nomes.slice(0,-1).join(', ')+' e '+nomes.at(-1):nomes[0];
 const sen=nivel==='senior';
 const ab=[{personagem:'renata',expressao:'sorrindo',texto:'Senta aí, {jogador}. Pode tirar essa cara de preocupado, é notícia boa. Chamei a Helena e o Eduardo também.'},
  {personagem:'renata',expressao:'neutro',texto:'Eu acompanhei o seu trabalho de perto. Foram '+k.n+' entregas'+(k.n?', '+k.prim+' delas certas logo na primeira tentativa,':'')+' e o seu '+k.forte+' '+(sen?'virou referência por aqui.':'melhorou muito desde que você chegou.')+(lista?' E o pessoal confia em você: '+lista+' falam muito bem do seu trabalho.':' E a equipe está aprendendo a contar com você, isso também pesa.')}];
 const fim=(proj.final||[]).map(l=>({...l}));
 const R={
  cuidado:{texto:'Obrigado por confiar em mim. Eu não teria chegado aqui sem a ajuda de vocês.',af:{renata:3,helena:2},resp:{personagem:'renata',expressao:'sorrindo',texto:'E a gente não teria um analista assim sem você. O mérito é seu, {jogador}.'}},
  curiosidade:{texto:'E o que muda no meu dia a dia?',af:{eduardo:3},resp:{personagem:'eduardo',expressao:'sorrindo',texto:sen?'Mais gente olhando para o seu trabalho, decisões maiores e uma sala só sua. A Renata te mostra tudo amanhã.':'Pedidos maiores, mais autonomia e um lugar novo para trabalhar. A Renata te mostra amanhã.'}},
  humor:{texto:'Isso quer dizer café de graça?',af:{renata:3,caio:1},resp:{personagem:'renata',expressao:'sorrindo',texto:'Café sempre foi de graça, {jogador}. Agora você só não tem mais desculpa para não lavar a xícara.'}},
  atravessada:{texto:'Já não era sem tempo.',af:{eduardo:-3,renata:-1},resp:{personagem:'eduardo',expressao:'neutro',texto:'Confiança se constrói devagar, {jogador}. Mas está registrado.'}}};
 /* a Renata não oferece mais trocar de personagem: fala da roupa nova do cargo */
 for(const l of fim)if(l.personagem==='renata'&&/visual novo/.test(l.texto))l.texto=sen?'Etapa nova, responsabilidades novas e roupa nova de novo. Amanhã você já chega com cara de sênior!':'E a parte boa: fase nova, desafios novos e roupa nova para combinar. Amanhã você já chega com cara de pleno!';
 if(fim.length){const u=fim.at(-1);u.escolhas=Object.entries(R).map(([j,r])=>({id:'promo-'+j,jeito:j,texto:r.texto,afinidade:r.af,resposta:[r.resp]}));}
 hcPromoCartao(k,nivel);
 speak([...ab,...fim],{title:'Sala da Renata · '+(proj.conquista||'Promoção'),semAdiar:true,onfinish:()=>{document.getElementById('hc-promo-num')?.remove();hcPromoAplicar(proj);}});
}
/* cartão "Seus números" ao lado da conversa (some no fim) */
function hcPromoCartao(k,nivel){document.getElementById('hc-promo-num')?.remove();const c=el('div',undefined,'');c.id='hc-promo-num';
 c.style.cssText='position:fixed;right:24px;top:24px;z-index:9999;background:#f6f1e6;border-radius:18px;padding:16px 18px;box-shadow:0 14px 34px #0006;font:15px Nunito,"Segoe UI",system-ui,sans-serif;color:#1f2d3d;width:290px';
 const fotos=k.confia.map(id=>portraits[id]?.sorrindo||portraits[id]?.neutro).filter(Boolean);
 c.innerHTML='<div style="font-size:12px;font-weight:800;letter-spacing:.14em;color:#5f8460;margin-bottom:10px">SEUS NÚMEROS</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">'
  +[['ENTREGAS',k.n],['DE PRIMEIRA',k.prim],['PONTO FORTE',k.forte]].map(([a,b])=>'<div style="background:#fff;border-radius:12px;padding:8px 10px"><div style="font-size:11px;color:#5c6b7a;letter-spacing:.08em">'+a+'</div><b style="font-size:22px;color:#2a4059">'+esc(b)+'</b></div>').join('')
  +'<div style="background:#fff;border-radius:12px;padding:8px 10px"><div style="font-size:11px;color:#5c6b7a;letter-spacing:.08em">QUEM CONFIA</div><div style="display:flex;gap:3px;margin-top:4px">'+(fotos.map(s=>'<img src="'+s+'" alt="" style="width:28px;height:28px;border-radius:50%;object-fit:cover">').join('')||'—')+'</div></div></div>';
 document.body.append(c);}
function hcPromoAplicar(proj){
 const nivel=(proj.promove||'pleno'),nome=nivel==='senior'?'sênior':'pleno';
 transaction(()=>{if(state.flags)delete state.flags.promo;});
 hcAplaudirPromo();
 try{const k='hc-player-profile-v1',p=JSON.parse(localStorage.getItem(k)||'{}'),ordem=['junior','pleno','senior'];if(ordem.indexOf(p.careerLevel)<ordem.indexOf(nivel)){p.careerLevel=nivel;p.appearanceChosenLevel=nivel;   /* mesmo personagem: sem a tela "Escolha para a nova etapa" */localStorage.setItem(k,JSON.stringify(p));try{globalThis.dispatchEvent(new CustomEvent('hc-nivel',{detail:nivel}));}catch{}}}catch{}
 transaction(()=>addNote(state,'Promoção: analista '+nome+'.'));celebrate(nivel);
 setTimeout(()=>hcCenaPromocao(nivel),1800);   /* 2 s de palmas antes do carrossel */
 toast('🎉 Promoção: agora você é analista '+nome+'!');refreshRail();   /* sem a tela de trocar de personagem (David, 27/11): só a roupa do cargo muda */
 const tela=document.getElementById('hc-player-opening');if(tela?.open&&/nova etapa/.test(tela.textContent))try{tela.close();}catch{}
}
/* palmas: quem está perto (mesmo andar, até 9 m) aplaude; quem tem vínculo no nível mais baixo fica parado */
function hcAplaudirPromo(){try{const o=root.hcOffice,p=o.player().pos,andar=o.floor(),porNome=Object.fromEntries(Object.entries(NPC_KEYS).map(([id,k])=>[k,id]));
 try{o.focoJogador?.();}catch{}
 setTimeout(()=>{for(const n of o.people())if((n.floor||0)===andar){const a=n.pose?.anchor||n.placement;if(Math.hypot(a.x-p.x,a.z-p.z)>=9)continue;const id=porNome[n.name];
  let frio=false;try{frio=id&&nivelVinculo(state,id).idx===0;}catch{}if(!frio)o.gesto(n.name,'palmas');}},300);}catch{}}
/* o jogador gira devagar, de perto (quadro "Roupa nova" do carrossel) */
function hcGiraJogador(ms){try{const o=root.hcOffice;o.focoJogador?.();const t0=performance.now();const passo=t=>{const f=Math.min(1,(t-t0)/ms);o.girar?.(f*Math.PI*2);if(f<1)requestAnimationFrame(passo);};requestAnimationFrame(passo);}catch{}}
/* a barra de baixo mostra o cargo atual (antes ficava "Analista júnior" mesmo depois da promoção) */
setInterval(()=>{try{const s=document.querySelector('#hc-integrated .hc-career strong'),t='Analista '+({junior:'júnior',pleno:'pleno',senior:'sênior'}[rank()]||'júnior');if(s&&s.textContent!==t)s.textContent=t;}catch{}},1500);
