"""[1.7.0] #24 E-mail novo do computador (opção 2, escolhida pelo David em 25/12/2026).
HookZap = conversa; e-mail = assunto sério: pedidos formais e cartas de empresas de fora.
Lista na esquerda, mensagem na direita, mais novo em cima, não lido em negrito, botão "Abrir a tarefa".
As mensagens fixas antigas (Helena, Marcos e Renata, da base projetos_empresa.csv) saem da caixa."""
import re
import hcmod

# ---------- campanha: quem sabe dos pedidos, da hora e do que já foi lido ----------
CAMPANHA = r'''/* [1.7.0] #24 e-mail */
const HC_CARTAS_CENA=['N03','N06'];
function hcEmailAgora(){try{const e=root.hcTasks?.now?.().elapsed;return Number.isFinite(e)?480+e:null;}catch{return null;}}
function hcEmailMarcaHora(){const velho=!state.flags?.emailsHora,h=state.flags?.emailsHora||{},n=HC_CARTAS_CENA.filter(c=>state.scenes?.[c]&&!(('carta:'+c) in h)).map(c=>'carta:'+c);
 const a=state.exAvisado,e=a&&missionById.get(a);if(e?.canal==='email'&&!(a in h))n.push(a);
 if(n.length||velho){const t=velho?null:hcEmailAgora();   /* partida de versão anterior: o que já tinha chegado fica sem hora */transaction(()=>{const f=(state.flags??={}).emailsHora??={};for(const k of n)f[k]=t;});}}
root.hcCampaign.emails=()=>{hcEmailMarcaHora();const h=state.flags?.emailsHora||{},l=state.flags?.emailsLidos||{};
 const pedidos=EXERCICIOS.filter(e=>e.canal==='email'&&(state.missions[e.id]||state.exAvisado===e.id)).map(e=>{const p=content.elenco?.[e.owner]||{},feito=!!state.missions[e.id]?.approved;
  return {id:e.id,tipo:'pedido',name:e.de||p.nome||actorName(e.owner),role:p.funcao||'',subject:e.title,texto:String(e.request).replace(/\{jogador\}/g,profile()?.name||'você'),hora:h[e.id]??null,feito,lido:feito||!!l[e.id],ordem:ORDEM.indexOf(e.id)};});
 const cartas=HC_CARTAS_CENA.filter(c=>state.scenes?.[c]).map(c=>({id:'carta:'+c,tipo:'carta',cena:c,hora:h['carta:'+c]??null,lido:!!l['carta:'+c]}));
 return {pedidos,cartas};};
root.hcCampaign.emailLido=id=>{if(!state.flags?.emailsLidos?.[id])transaction(()=>{((state.flags??={}).emailsLidos??={})[id]=true;});};
root.hcCampaign.emailAbrir=id=>{if(!state.missions[id]){const e=exercicioDisponivel();if(e?.id===id){transaction(()=>{((state.flags??={}).zapLidos??={})[id]=true;});aceitarExercicio(e);}}
 selectedMission=state.missions[id]?id:null;return 'tasks';};'''

# ---------- estação: a tela ----------
TELA = r'''/* [1.7.0] #24 e-mail: lista na esquerda, mensagem na direita */
let emSel=null,emAba='entrada',emAss='';
function emNome(){return playerName();}
function emPartes(t){t=String(t).trim();const n=emNome().replace(/[.*+?^${}()|[\]\\]/g,'\\$&');let oi='',fim='';
 let m=t.match(new RegExp('^((?:Bom dia|Boa tarde|Oi|Olá), )?'+n+'[,.!:]\\s*'));if(m){oi=(m[1]||'')+emNome()+(m[1]?'.':',');t=t.slice(m[0].length);t=t.charAt(0).toUpperCase()+t.slice(1);}
 m=t.match(/(?:\s(Obrigad[oa]),)?\s(Eduardo Ferraz|Arnaldo Peixoto|Sérgio|Bia)\.$/);if(m){fim=[m[1]?m[1]+',':'',m[2]].filter(Boolean);t=t.slice(0,m.index);}
 const ps=[];for(const bloco of t.split(/\n+/)){const f=bloco.split(/(?<=[.?!])\s+(?=[A-ZÀ-Ú])/);for(let i=0;i<f.length;i+=2)ps.push(f.slice(i,i+2).join(' '));}
 return {oi,ps:ps.filter(Boolean),fim};}
function emHora(at){if(!Number.isFinite(at))return '';const h=String(Math.floor(at%1440/60)).padStart(2,'0')+':'+String(Math.floor(at%60)).padStart(2,'0'),dia=Math.floor(at/1440)+1,ag=zapNow(),hoje=ag==null?0:Math.floor(ag/1440)+1;return dia===hoje?h:'Dia '+dia;}
function emHoraToda(at){if(!Number.isFinite(at))return '';const x=emHora(at);return x.startsWith('Dia')?x+', '+zapStamp(at).split(' · ')[1]:'Hoje, '+x;}
function emLista(){let d=null;try{d=hcCampanhaPai()?.emails?.();}catch(e){console.warn(e);}const l=[];
 for(const p of d?.pedidos||[]){const x=emPartes(p.texto);l.push({...p,...x,previa:x.ps.join(' ')});}
 for(const c of d?.cartas||[]){const m=HC_EMAILS_TRAMA.find(m=>m.cena===c.cena);if(m)l.push({...m,...c,ordem:-1,oi:'',ps:m.body.flatMap(t=>playerText(t).split(/(?<=\.) (?=Atenciosamente,)/)),fim:'',previa:m.preview});}
 const v=people.find(p=>p.retailResponse);if(v)l.push({id:'varejo',tipo:'varejo',name:v.name,role:v.role,subject:v.subject,hora:null,lido:readMessages.has('varejo'),feito:!!retailDone(),ordem:-2,oi:'',cru:v.body,ps:[],fim:'',previa:v.preview||'',acao:v.action});
 return l.sort((a,b)=>(b.hora??-1)-(a.hora??-1)||(b.ordem??0)-(a.ordem??0));}
function emNaoLidos(){return emLista().filter(m=>!m.lido).length;}
function emFiltro(l){return emAba==='resolvidos'?l.filter(m=>m.feito):emAba==='cartas'?l.filter(m=>m.tipo==='carta'):l;}
function emFoto(m){return m.tipo==='carta'?`<span class="em-ini" style="background:${m.color}">${esc(m.initials)}</span>`:teamPortrait({name:m.name,initials:m.name.split(' ').map(x=>x[0]).slice(0,2).join('')});}
function emCorpo(m){if(!m)return '<div class="em-vazio"><b>Nenhum e-mail por aqui.</b><span>Pedido formal da diretoria e carta de empresa de fora chegam nesta caixa. O dia a dia com a equipe é no HookZap.</span></div>';
 const bt=m.tipo==='pedido'?(m.feito?`<div class="em-pe"><span class="em-ok">✓ Resolvido</span><button type="button" class="em-ver" data-em-abrir="${esc(m.id)}">Ver a entrega</button></div>`:`<div class="em-pe"><button type="button" class="em-bt" data-em-abrir="${esc(m.id)}">Abrir a tarefa ${icon('arrow')}</button></div>`):m.tipo==='varejo'?`<div class="em-pe"><button type="button" class="em-bt" data-retail="delivery-files">${esc(m.acao)} ${icon('arrow')}</button></div>`:'';
 return `<h2>${esc(m.subject)}</h2><div class="em-de">${emFoto(m)}<div><b>${esc(m.name)}</b><small>${esc(m.role)}${m.role?' · ':''}para mim</small></div><time>${emHoraToda(m.hora)}</time></div><div class="em-tx">${m.oi?`<p>${esc(m.oi)}</p>`:''}${m.cru?m.cru.map(t=>`<p>${t}</p>`).join(''):m.ps.map(t=>`<p>${esc(t)}</p>`).join('')}${m.fim?`<p>${m.fim.map(esc).join('<br>')}</p>`:''}</div>${bt}`;}
function inbox(){let tudo=emLista();const vis=emFiltro(tudo);let m=vis.find(x=>x.id===emSel)||vis[0];emSel=m?.id||null;
 if(m&&!m.lido){m.lido=true;if(m.id==='varejo'){readMessages.add('varejo');putLocal('hc-computer-read',JSON.stringify([...readMessages]));}else hcCampanhaPai()?.emailLido?.(m.id);}
 const n=tudo.filter(x=>!x.lido).length;emAss=tudo.map(x=>x.id+(x.feito?1:0)).join();
 return `<div class="em"><section class="em-col" aria-label="Mensagens"><div class="em-abas" role="group" aria-label="Filtrar e-mails">${[['entrada','Entrada'+(n?' · '+n:'')],['resolvidos','Resolvidos'],['cartas','Cartas']].map(([k,t])=>`<button type="button" data-em-aba="${k}" class="${emAba===k?'on':''}" aria-pressed="${emAba===k}">${t}</button>`).join('')}</div><div class="em-lista">${vis.map(x=>`<button type="button" class="em-it ${x.lido?'':'novo'} ${x.id===emSel?'sel':''}" data-em="${esc(x.id)}">${emFoto(x)}<span class="em-r"><span class="em-t"><span>${esc(x.name)}</span><time>${x.feito?'<i title="Resolvido">✓</i> ':''}${emHora(x.hora)}</time></span><span class="em-s">${esc(x.subject)}</span><span class="em-p">${esc(x.previa)}</span></span></button>`).join('')||`<div class="em-nada">${emAba==='cartas'?'Nenhuma carta ainda.':emAba==='resolvidos'?'Nada resolvido ainda.':'Caixa vazia.'}</div>`}</div></section><article class="em-msg" aria-live="polite">${emCorpo(m)}</article></div>`;}
function emRedesenha(){const y=document.querySelector('.em-lista')?.scrollTop||0;render();const l=document.querySelector('.em-lista');if(l)l.scrollTop=y;}
function emTique(){if(current==='inbox'&&document.querySelector('.em')&&emLista().map(x=>x.id+(x.feito?1:0)).join()!==emAss)emRedesenha();}
document.addEventListener('click',e=>{const t=e.target.closest('[data-em],[data-em-aba],[data-em-abrir]');if(!t)return;e.preventDefault();e.stopPropagation();
 if(t.dataset.emAba){emAba=t.dataset.emAba;emSel=null;render();return;}
 if(t.dataset.em){emSel=t.dataset.em;emRedesenha();return;}
 const r=hcCampanhaPai()?.emailAbrir?.(t.dataset.emAbrir);if(r)window.hcDesk?.abrir(r);},true);
'''

CSS = r'''<style id="hc-email-170">
/* [1.7.0] #24 e-mail novo */
body.workstation[data-view="inbox"].hcd-janela #content{padding:0!important;max-width:none!important;margin:0!important;flex:1 1 0!important;min-height:0!important;overflow:hidden!important}
body.workstation[data-view="inbox"] #content>.view{height:100%!important;padding:0!important;margin:0!important}
.em{display:flex;background:#fff;color:#22304a;font-family:inherit;width:100%;height:100%;min-height:0;overflow:hidden}
.em button{font-family:inherit;cursor:pointer}
.em-col{width:min(430px,38%);flex:none;display:flex;flex-direction:column;border-right:1px solid #e4dfd3;background:#faf8f3;min-height:0}
.em-abas{display:flex;gap:6px;padding:12px 14px;border-bottom:1px solid #e4dfd3;flex:none}
.em-abas button{padding:9px 14px;border-radius:99px;font-size:15px;color:#49536a;background:none;border:0;box-shadow:none;white-space:nowrap}
.em-abas button:hover{background:#ece7da}.em-abas button.on{background:#282b56;color:#fff}
.em-lista{overflow:auto;flex:1;min-height:0}
.em-it{display:flex;gap:13px;width:100%;padding:14px 16px;border:0;border-bottom:1px solid #ebe7dd;border-radius:0;background:none;color:#5d667a;font-size:15px;text-align:left;align-items:flex-start;box-shadow:none}
.em-it:hover{background:#f3eee1}.em-r{flex:1;min-width:0;display:block}
.em-t{display:flex;justify-content:space-between;gap:8px;font-size:16px}.em-t>span,.em-s,.em-p{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.em-t time{flex:none;font-size:14px}.em-t i{font-style:normal;color:#28602f;font-weight:700}
.em-s{display:block;margin:3px 0}.em-p{display:block;font-size:14px;color:#6f7789}
.em-it.novo{color:#1b2740}.em-it.novo .em-t,.em-it.novo .em-s{font-weight:700}.em-it.sel{background:#fdf0cf;box-shadow:inset 5px 0 #f2bf45;color:#1b2740}
.em .team-avatar,.em .em-ini{width:42px!important;height:42px!important;border-radius:50%!important;border:0!important;box-shadow:none!important;flex:none}
body.workstation .em .team-avatar{background-color:#dfe3ee!important}
.em-lista,.em-msg{scrollbar-width:thin;scrollbar-color:#b9b2a0 transparent}.em-lista::-webkit-scrollbar,.em-msg::-webkit-scrollbar{width:9px}.em-lista::-webkit-scrollbar-thumb,.em-msg::-webkit-scrollbar-thumb{background:#c4bda9;border-radius:9px}.em-lista::-webkit-scrollbar-track,.em-msg::-webkit-scrollbar-track{background:transparent}.em-lista::-webkit-scrollbar-button,.em-msg::-webkit-scrollbar-button{display:none}
.em .em-ini{display:grid;place-items:center;font-weight:600;font-size:15px;color:#4a3318}
.em-nada{padding:26px 18px;font-size:15px;color:#5d667a}
.em-msg{flex:1;min-width:0;overflow:auto;padding:26px 36px 30px}
.em-msg h2{font-size:25px;font-weight:600;line-height:1.3;margin:0 0 18px;color:#22304a}
.em-de{display:flex;gap:14px;align-items:center;font-size:17px}.em-de b{display:block;font-weight:600}.em-de small{display:block;font-size:14px;color:#5f687b;margin-top:2px}.em-de time{margin-left:auto;font-size:14px;color:#5f687b;white-space:nowrap}
.em .em-de .team-avatar,.em .em-de .em-ini{width:54px!important;height:54px!important}
.em-tx{font-size:17px;line-height:1.6;margin:20px 0 22px;max-width:760px}.em-tx p{margin:0 0 12px;font-size:17px;line-height:1.6;color:#22304a}
.em-pe{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.em .em-bt{font-weight:600;font-size:17px;border:0;border-bottom:4px solid #cf9a25;background:#f2bf45;color:#2b2410;border-radius:10px;padding:12px 20px;display:inline-flex;gap:10px;align-items:center}.em .em-bt:hover{background:#f7cb5d}.em-bt svg{width:20px;height:20px}
.em-ok{background:#dcedd9;color:#28602f;border-radius:99px;padding:8px 16px;font-size:15px;font-weight:600}.em .em-ver{background:none;border:1px solid #cfc8b6;color:#3a4560;border-radius:10px;padding:9px 16px;font-size:15px}
.em-vazio{height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:8px;color:#5d667a;font-size:16px;line-height:1.5}.em-vazio b{font-size:20px;color:#22304a}.em-vazio span{max-width:430px}
.em button:focus-visible{outline:3px solid #336791;outline-offset:-3px}
</style>
'''


def _um(t, a, b, nome):
    assert t.count(a) == 1, (nome, t.count(a)); return t.replace(a, b)


def _campanha(t):
    i = t.index("/* [1.4.2] #34 pedidos que chegam por e-mail"); f = t.index('\n', i)
    linha = t[i:f]; corte = linha.rindex('});') + 3
    assert linha[corte:].strip() == '', linha[corte:][:200]
    t = t[:i] + CAMPANHA + t[f:]
    return _um(t, " const e=exercicioDisponivel();if(!e||state.exAvisado===e.id)return;", " hcEmailMarcaHora();const e=exercicioDisponivel();if(!e||state.exAvisado===e.id)return;", 'hora')


def _estacao(t):
    i = t.index('function hcTramaEmails(){'); f = t.index('function fileView(){', i)
    t = t[:i] + TELA + t[f:]
    t = _um(t, "inboxSelected=people.findIndex(p=>p.retailResponse);go('inbox')", "emAba='entrada';emSel='varejo';go('inbox')", 'varejo')
    t = _um(t, "if(v==='inbox')markRead(inboxSelected);", "", 'go')
    t = _um(t, "['inbox','E-mail · projetos','mail']", "['inbox','E-mail','mail']", 'menu')
    t = _um(t, "Projetos, bases e entregas ficam no e-mail.", "Pedido formal e carta de fora chegam por e-mail.", 'rodapé')
    t = _um(t, "catch{conta.hookzap=0;}", "catch{conta.hookzap=0;}\n  try{conta.inbox=emNaoLidos();emTique();}catch(e){conta.inbox=0;}", 'aviso')
    t = _um(t, "Pedido rápido chega pelo HookZap. Projeto maior, com prazo e anexo, chega por **E-mail**.\\n\\nOs anexos e as bases", "Conversa do dia a dia chega pelo HookZap. Assunto sério chega por **E-mail**: pedido do Eduardo, do seu Arnaldo e carta de empresa de fora.\\n\\nOs anexos e as bases", 'tour')
    return _um(t, '<style id="hc-pc2">', CSS + '<style id="hc-pc2">', 'estilo')


def aplicar(h):
    h = hcmod.editar(h, "/* [1.4.2] #34 pedidos que chegam por e-mail", _campanha, 'email campanha')
    return hcmod.editar(h, 'function hcTramaEmails(){', _estacao, 'email estação')
