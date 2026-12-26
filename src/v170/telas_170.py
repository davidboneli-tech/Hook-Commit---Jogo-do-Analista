"""[1.7.0] parte 2 · telas (notas do teste da 1.6.0):
 #2 #21 barra de baixo sempre numa faixa só; vistas e andares em duas chaves (opção 2), sem a escolha de sala
 #5 caixas da entrega em azul-clarinho (verde-clarinho quando o número veio do código)
 #14 Tarefas: "Em andamento" e "Concluídas" na barra amarela
 #15 "Antes de seguir" cita os extras abertos e abre cada um; na licença da Helena quem avisa é o Marcos
 #16 Minha carreira segue o cargo e as entregas
 #25 cartão de conversa novo
 #33 sai o programa Arquivos
 #35 cada comando num lugar só"""
import re
import hcmod
from hcmod import trocar


def _um(t, a, b, nome, n=1):
    assert t.count(a) == n, (nome, t.count(a)); return t.replace(a, b)


# ---------------------------------------------------------------- barra de baixo
BARRA_CSS = """html body #hc-integrated .hc-city-console .hc-dashboard > .hc-nav.hc-nav-barra{order:9!important;display:flex!important;flex-direction:row!important;align-items:center!important;gap:7px!important;flex:none!important;margin:0 4px 0 auto!important;padding:0!important;background:none!important;border:0!important;box-shadow:none!important;width:auto!important;height:auto!important;min-height:0!important;max-height:none!important;position:static!important;overflow:visible!important}
html body #hc-integrated .hc-city-console .hc-nav-barra :is(.hc-nav-heading,#hc-location,#hc-floor-name,.hc-destination,#hc-go-room,#hc-floor-controls,.hc-camera-pad){display:none!important}
html body #hc-integrated .hc-city-console .hc-nav-barra :is(.hc-zoom,.hc-andares){display:flex!important;flex-direction:row!important;gap:0!important;margin:0!important;padding:4px!important;background:#1b1d40!important;border-radius:999px!important;box-shadow:inset 0 0 0 1px #4a4f80!important;width:auto!important}
html body #hc-integrated .hc-city-console .hc-nav-barra button{position:relative!important;height:36px!important;min-height:0!important;min-width:0!important;width:auto!important;padding:0 10px!important;margin:0!important;border:0!important;border-radius:999px!important;background:transparent!important;box-shadow:none!important;color:#c9cce6!important;font:400 14px/1 Lexend,"Segoe UI",sans-serif!important;white-space:nowrap!important;cursor:pointer}
html body #hc-integrated .hc-city-console .hc-nav-barra button:hover{color:#fff!important}
html body #hc-integrated .hc-city-console .hc-nav-barra button[aria-pressed=true]{background:#f3d58d!important;color:#282b56!important;font-weight:600!important}
html body #hc-integrated .hc-city-console .hc-nav-barra button:focus-visible{outline:2px solid #f3d58d!important;outline-offset:1px}
html body #hc-integrated .hc-city-console .hc-nav-barra button.hc-chama::after{content:"";position:absolute;right:2px;top:3px;width:9px;height:9px;border-radius:50%;background:#f0a33a}
/* tela menor: sentado entra o botão Levantar e a barra não pode passar da borda */
@media(max-width:1450px){html body #hc-integrated .hc-city-console .hc-nav-barra button{padding:0 8px!important;font-size:13px!important}html body #hc-integrated .hc-city-console .hc-dashboard{gap:5px!important}html body #hc-integrated section.hc-city-console.hc-city-console :is(.hc-dashboard > .hc-padrao, .hc-action-dock > .hc-action){flex:none!important;min-width:0!important;padding:2px 7px!important}html body #hc-integrated .hc-city-console .hc-dashboard > .hc-nav.hc-nav-barra{gap:5px!important;margin:0 2px 0 auto!important}}
@media(max-width:1330px){html body #hc-integrated .hc-city-console .hc-game-clock .hc-clock-shift{display:none!important}html body #hc-integrated .hc-city-console .hc-nav-barra button{padding:0 6px!important}}
"""

BARRA_JS = """ const montar=()=>{const root=document.getElementById('hc-integrated'),dash=root?.querySelector('.hc-dashboard'),save=root?.querySelector('#hc-save-open'),
   nav=root?.querySelector('#hc-city-explore')||root?.querySelector('.hc-nav');
  if(!dash||!save||!nav||!root.querySelector('.hc-campaign-launch'))return false;
  /* [1.7.0] #2 a classe entra sempre: sem ela a barra dobrava de altura */
  nav.classList.add('hc-nav-barra');if(nav.parentElement!==dash||nav.nextElementSibling!==save)dash.insertBefore(nav,save);root.classList.remove('hc-nav-open');
  if(!nav.querySelector('.hc-andares')){const g=document.createElement('div');g.className='hc-andares';g.setAttribute('role','group');g.setAttribute('aria-label','Andar');
   g.innerHTML='<button type="button" data-andar="0">Térreo</button><button type="button" data-andar="1">2º andar</button>';nav.querySelector('.hc-zoom').after(g);
   g.onclick=e=>{const b=e.target.closest('[data-andar]');if(b&&+b.dataset.andar!==root.hcOffice?.floor?.())root.querySelector('#hc-floor').click();};
   const pinta=()=>{const f=root.hcOffice?.floor?.();if(f===undefined)return;for(const b of g.children){const v=String(+b.dataset.andar===f);if(b.getAttribute('aria-pressed')!==v)b.setAttribute('aria-pressed',v);b.classList.toggle('hc-chama',v==='false'&&root.dataset.hcOutroAndar==='1');b.title=b.classList.contains('hc-chama')?'A próxima conversa é neste andar':'';}};
   pinta();setInterval(pinta,300);}
  return true;};"""


def _barra(t):
    b = hcmod.bruto
    i = t.index('<script id="hc-131-barra-js">'); f = t.index('</script>', i) + 9
    t = t[:i] + t[f:]
    i = t.index('<style id="hc-131-barra">'); f = t.index('</style>', i)
    est = '\n'.join(l for l in t[i:f].split('\n') if not l.startswith('#hc-integrated .hc-dashboard>.hc-nav'))
    t = t[:i] + est + t[f:]
    i = t.index('html body #hc-integrated .hc-city-console .hc-dashboard > .hc-nav.hc-nav-barra{')
    f = t.index('html body #hc-integrated .hc-city-console .hc-dashboard > .hc-game-clock{width:auto', i)
    t = t[:i] + b(BARRA_CSS) + t[f:]
    i = t.index(" const montar=()=>{const root=document.getElementById('hc-integrated'),dash=")
    f = t.index('return true;};', i) + len('return true;};')
    return t[:i] + b(BARRA_JS) + t[f:]


# ---------------------------------------------------------------- campanha
CARTAO = r"""/* [1.7.0] #25 cartão da conversa: quem chama, onde a pessoa está e um botão só */
const HC_SALA={'Dados e recreação':'Sala de dados','Cozinha':'Copa','Patrícia':'Atendimento','Renata · RH':'RH','Sérgio':'Operação','Eduardo':'Sala do Eduardo','Roberto':'Comercial','Diego':'Marketing','Seu Arnaldo':'Sala do seu Arnaldo','Tereza':'Financeiro','Administrativo · apoio':'Administrativo','Sala servidor':'Sala do servidor'};
function hcOndeEsta(id){let andar=null,sala='';try{const n=root.hcOffice.people().find(p=>p.name===NPC_KEYS[id]);if(n){andar=n.floor;const s=id==='lucia'?'Secretaria':root.hcOffice.salaDe(n.name)||'';sala=/^Reunião/.test(s)?'Sala de reunião':HC_SALA[s]||s;}}catch{}return {andar:andar===null?'':andar?'2º andar':'Térreo',sala};}
function sceneCard(c){
 const id=hcVoltaPronta(c)?HC_VOLTA[c.id][0].personagem:c.falas.find(l=>NPC_KEYS[l.personagem])?.personagem||c.falas[0].personagem,onde=hcOndeEsta(id);
 const d=document.createElement('dialog');d.className='hc-cartao-conversa';d.setAttribute('aria-label',c.titulo);
 const x=button('✕',()=>d.close());x.className='hc-cc-x';x.setAttribute('aria-label','Fechar');
 const topo=el('div',undefined,'hc-cc-quem'),im=document.createElement('img'),nm=el('div');im.src=portraits[id]?.neutro||'';im.alt='';nm.append(el('b',actorName(id)),el('small',content.elenco[id]?.funcao||''));topo.append(im,nm);
 const lugar=el('p',undefined,'hc-cc-onde');lugar.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.500C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/></svg>';
 lugar.append(el('span',onde.sala||String(c.local).replace(/\s*[(,].*$/,'')));if(onde.andar)lugar.append(el('i',onde.andar));
 const ir=button('Ir conversar',()=>{d.close();startScene(c);});ir.className='hc-cc-ir';
 d.append(x,topo,el('h2',c.titulo),lugar,ir);document.body.append(d);d.addEventListener('close',()=>d.remove());d.showModal();ir.focus();return d;}
/* [1.7.0] #15 #31 "Antes de seguir": quem avisa cita os extras abertos e abre cada um */
function hcExtrasAbertos(){return (state.optional||[]).filter(id=>!/^(ex|pl|sn|tp)\d/.test(id)&&state.missions[id]&&!state.missions[id].approved).map(id=>missionById.get(id)).filter(Boolean);}
function hcDono(m){if(m.de)return 'de '+m.de;const n=actorName(m.owner).split(' ')[0];return (new Set(['helena','patricia','renata','tereza','camila','lourdes','lucia','bianca']).has(m.owner)?'da ':'do ')+n;}
function hcAbrirTarefa(id){selectedMission=id;hcIrAoComputador();let n=0;const t=setInterval(()=>{const w=document.querySelector('.hc-computer-overlay iframe')?.contentWindow;if(root.hcComputerOpen&&w?.hcDesk&&w.document.querySelector('.hc-campaign-workspace')){clearInterval(t);selectedMission=id;w.hcDesk.abrir('tasks');renderWorkspace();}else if(++n>500)clearInterval(t);},250);}
function hcQuemAvisa(){return hcAusente('helena')?'marcos':'helena';}
function hcAntesDeSeguir(w){
 const quem=hcQuemAvisa(),n=faltamNoLote(w),ext=hcExtrasAbertos(),falta=n>1?'faltam '+n+' pedidos':'falta 1 pedido',l=[];
 if(quem==='helena')l.push(['sorrindo','Antes de seguir, {jogador}: ainda '+falta+' da equipe. Quando você entregar, a gente continua de onde parou.']);
 else l.push(['neutro','{jogador}, a Helena me pediu pra ficar de olho enquanto ela cuida do pai. Ainda '+falta+' da equipe. Você entrega e a gente continua de onde parou.']);
 if(ext.length){const lista=ext.map(m=>'"'+m.title+'", '+(m.owner==='marcos'&&quem==='marcos'?'que é meu':hcDono(m))).join(', e ').replace(/^(.*), e (.*), e /,'$1, $2, e '),v=ext.length>1,meu=quem==='marcos'&&ext.some(m=>m.owner==='marcos');
  l.push(quem==='helena'?['neutro','E tem '+(v?ext.length+' extras abertos':'um extra aberto')+': '+lista+'. '+(v?'Eles não travam':'Ele não trava')+' a história, mas também não '+(v?'somem sozinhos':'some sozinho')+'. Eu já tentei esperar.']
   :['neutro','E tem '+(v?ext.length+' extras abertos':'um extra aberto')+': '+lista+'. '+(meu?'Não tô cobrando. Só tô olhando pra impressora enquanto falo.':'Não '+(v?'travam':'trava')+' nada. Mas chamado aberto, eu sei por experiência, não fecha sozinho.')]);}
 speak(l.map(([expressao,texto])=>({personagem:quem,expressao,texto})),{title:'Antes de seguir',choices:[{id:'pc',texto:'💻 Ir para o computador'},...ext.map(m=>({id:m.id,texto:'📄 Abrir "'+m.title+'"'}))],onchoice:o=>{closeDialogue();if(o.id==='pc')hcIrAoComputador();else hcAbrirTarefa(o.id);}});}
"""

CARTAO_CSS = (
    ".hc-cartao-conversa{position:fixed;inset:0;margin:auto;height:fit-content;box-sizing:border-box;overflow:visible;width:min(440px,calc(100vw - 28px))!important;border:0!important;border-radius:20px!important;background:#fffefa!important;color:#282b56!important;padding:28px!important;font-family:Lexend,'Segoe UI',sans-serif!important;box-shadow:0 10px 30px #1b1d4055!important}"
    ".hc-cartao-conversa::backdrop{background:#143b4b66}.hc-cartao-conversa button{cursor:pointer}.hc-cartao-conversa .hc-cc-x{position:absolute;right:18px;top:18px;width:38px;height:38px;min-height:0!important;margin:0!important;padding:0!important;border:0!important;border-radius:10px!important;background:#f1eee6!important;color:#596277!important;box-shadow:none!important;font-size:17px!important}"
    ".hc-cc-quem{display:flex;gap:14px;align-items:center;padding-right:44px}.hc-cc-quem img{width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:top;background:#dfe3ee}.hc-cc-quem b{display:block;font-size:19px;font-weight:600}.hc-cc-quem small{font-size:15px;color:#596277}"
    ".hc-cartao-conversa h2{font-size:25px!important;font-weight:600!important;margin:20px 0 10px!important;color:#282b56!important;line-height:1.25!important}"
    ".hc-cc-onde{display:flex;align-items:center;gap:8px;font-size:17px;color:#40486a;margin:0}.hc-cc-onde svg{width:22px;height:22px;fill:none;stroke:#5f43a8;stroke-width:2}.hc-cc-onde i{font-style:normal;font-weight:600;font-size:15px;background:#ece6f8;color:#4a3390;border-radius:999px;padding:4px 13px;margin-left:4px}"
    ".hc-cartao-conversa .hc-cc-ir{display:block;width:100%;margin:22px 0 0!important;height:56px;border:0!important;border-bottom:4px solid #4a3390!important;border-radius:12px!important;background:#5f43a8!important;color:#fff!important;font:600 18px Lexend,'Segoe UI',sans-serif!important;box-shadow:none!important}.hc-cartao-conversa .hc-cc-ir:hover{background:#6d50ba!important}")

EXP_CSS = "html body #hc-integrated .hc-city-detail{right:96px!important}html body #hc-integrated .hc-city-detail .hc-city-ir{display:block!important;width:100%!important;height:44px!important;margin:12px 0 0!important;border:0!important;border-bottom:3px solid #4a3390!important;border-radius:10px!important;background:#5f43a8!important;color:#fff!important;font:600 15px Lexend,'Segoe UI',sans-serif!important;box-shadow:none!important}.hcj-pausas{margin-top:14px}.hcj-pausas h3{margin:0 0 6px}"

LISTA = r""" /* [1.7.0] #14 pedido novo sempre em cima; o resto separado em Em andamento e Concluídas (botões na barra amarela) */
 const todas=hcListaTarefas(),lista=todas.filter(([,e])=>!!e.approved===(filtroTarefas==='concluidas'));if(filtroTarefas==='concluidas')lista.reverse();
 for(const [id,,def]of lista)body+='<article><h2>'+esc(def.title)+'</h2><p>Pedido '+esc(hcDono(def))+'</p>'+htmlButton(filtroTarefas==='concluidas'?'Ver a entrega':'Abrir tarefa',id)+'</article>';
 if(!lista.length)body+='<p class="hc-lista-vazia">'+(filtroTarefas==='concluidas'?'Nenhuma tarefa concluída ainda.':'Nenhuma tarefa em andamento agora.')+'</p>';}
 }
 workspace.innerHTML=body;hcFiltroBarra(doc,!abertaAgora&&state.onboarding!=='tutorial');
"""

LISTA_FN = r"""let filtroTarefas='abertas';
function hcListaTarefas(){return Object.entries(state.missions).map(([id,e])=>[id,e,missionById.get(id)]).filter(([,,d])=>d&&!d.parent);}
function hcFiltroBarra(doc,mostra){const bar=doc.getElementById('hcd-jbar');if(!bar)return;let g=bar.querySelector('.hcd-filtro');
 if(!g){g=doc.createElement('div');g.className='hcd-filtro';g.setAttribute('role','group');g.setAttribute('aria-label','Mostrar tarefas');g.hidden=true;bar.querySelector('small').after(g);}
 if(mostra&&g.hidden!==false){const p=bar.querySelector('small');if(p)p.textContent='';for(let e=workspace;e;e=e.parentElement)e.scrollTop=0;}g.hidden=!mostra;if(!mostra)return;const l=hcListaTarefas(),ok=l.filter(([,e])=>e.approved).length;g.replaceChildren();
 for(const [k,r,n]of [['abertas','Em andamento',l.length-ok],['concluidas','Concluídas',ok]]){const b=doc.createElement('button');b.type='button';b.textContent=r+' · '+n;b.setAttribute('aria-pressed',String(filtroTarefas===k));b.onclick=()=>{filtroTarefas=k;renderWorkspace();};g.append(b);}}
"""

TELA_CSS = r"""/* [1.7.0] #14 filtro na barra amarela */
#hcd-jbar .hcd-filtro{display:flex;gap:8px;margin-left:18px}#hcd-jbar .hcd-filtro[hidden],body:not([data-view=tasks]) #hcd-jbar .hcd-filtro{display:none}
html body #hcd-jbar .hcd-filtro button{height:34px;padding:0 15px;border:0;border-radius:999px;background:#fff5d6;color:#5b430a;font:600 14px Lexend,"Segoe UI",sans-serif;cursor:pointer;box-shadow:none}
html body #hcd-jbar .hcd-filtro button:hover{background:#fff}html body #hcd-jbar .hcd-filtro button[aria-pressed=true]{background:#282b56;color:#fff}
.hc-lista-vazia{color:#5d667a}
body.workstation .timeline .stage.hc-et-feito,body.workstation .timeline .stage.hc-et-feito *{opacity:1!important;filter:none!important}
/* [1.7.0] #5 caixas de resposta que se enxergam: azul para preencher, verde quando o número veio do código */
html body.workstation .hc-campaign-workspace :is(#hc-campaign-answer,label) :is(input,textarea):not([type=checkbox],[type=radio]){background:#e3effb!important;border:2px solid #7ba6d0!important;color:#1f3148!important}
html body.workstation .hc-campaign-workspace #hc-campaign-answer input[data-codigo]:not(:placeholder-shown){background:#e2f4e2!important;border-color:#74ab78!important;color:#1d3f24!important}
html body.workstation .hc-campaign-workspace :is(#hc-campaign-answer,label) :is(input,textarea)::placeholder{color:#55708c!important;opacity:1}
"""

CARREIRA = r"""/* [1.7.0] #16 Minha carreira: cargo de cada etapa e entregas por competência */
root.hcCampaign.carreira=()=>{const r=['junior','pleno','senior'].indexOf(rank()),ok=id=>!!state.missions[id]?.approved;
 const niveis=['ex','pl','sn'].map((p,i)=>{const ids=ORDEM.filter(id=>id.startsWith(p));return {feitas:ids.filter(ok).length,total:ids.length,situacao:i<r?'feito':i===r?'agora':i===r+1?'proxima':'depois'};});
 const feitas=Object.keys(state.missions).filter(ok).map(id=>[missionById.get(id),state.missions[id]]).filter(([d])=>d),txt=d=>[d.modelo,d.dados,d.request,...[].concat(d.hints||[]),...[].concat(d.exige||[])].join(' '),lang=([d,m])=>d.linguagem||(m.origem&&Object.values(m.origem)[0]?.linguagem)||'',conta=f=>feitas.filter(f).length;
 return {niveis,competencias:[['Entendimento da base',conta(([d])=>d.rows?.length>0)],['Qualidade dos dados',conta(([d])=>/strip|replace|duplica|repetid|dropna|fillna|isna|TRIM|DISTINCT|IS NULL|COALESCE|title\(|lower\(|upper\(/i.test(txt(d)))],['Python',conta(x=>lang(x)==='python')],['Filtros e agrupamentos',conta(([d])=>/groupby|GROUP BY|WHERE|HAVING|agrup|filtr|\bif /i.test(txt(d)))],['SQL',conta(x=>lang(x)==='sql')],['Comunicação da análise',conta(([d])=>!!(d.interpretacao||d.grafico||(d.fields?.length&&!d.exercicio)))]]};};
root.hcCampaign.irConversar=id=>{if(state.onboarding!=='ready'){toast('Conclua os três passos da integração para liberar as conversas.');return false;}return travelTo(id,()=>questions(id));};   /* [1.7.0] #35 "Conversar" fica no botão Equipe da barra */
root.hcCampaign.temAssunto=id=>hcQuemTemNovidade().includes(id);
"""


def _campanha(t):
    # #25
    i = t.index('function sceneCard(c){'); f = t.index('\n', i) + 1
    t = t[:i] + CARTAO + t[f:]
    # #15 #31
    i = t.index("const n=faltamNoLote(w),b=button('',()=>speak([{personagem:'helena'"); f = t.index("b.append(face('helena')", i)
    t = t[:i] + "const b=button('',()=>hcAntesDeSeguir(w));" + t[f:]
    t = _um(t, "b.append(face('helena'),el('span','💼','hc-campaign-badge'))", "b.append(face(hcQuemAvisa()),el('span','💼','hc-campaign-badge'))", 'rosto')
    # #35 um comando, um lugar
    i = t.index(" if(state.activeMain){const m=missionById.get(state.activeMain),b=button('',()=>openJournal());"); f = t.index('\n', i) + 1
    t = t[:i] + t[f:]
    i = t.index(" d.append(button('📋 Expediente: história, conversas e pausas'"); f = t.index('\n', i) + 1
    t = t[:i] + t[f:]
    t = _um(t, " d.append(button('Conversar com a equipe',()=>{d.close();showTeam();}),button('Configurações',()=>{d.close();settings();}));\n", " ambientList(d);\n", 'equipe e config')
    t = _um(t, " d.append(button('Salvar / backup',()=>{d.close();root.hcSaveManager.open();}));\n", "", 'salvar')
    t = _um(t, " d.append(button('Conversas do escritório',()=>{d.close();ambientList();}));\n", "", 'conversas')
    i = t.index('function showTeam(){'); f = t.index('\n', i) + 1
    t = t[:i] + t[f:]
    # as pausas entram direto no Expediente
    i = t.index('function ambientList(){'); f = t.index('\nfunction settings(){', i)
    a = t[i:f]
    a = _um(a, "function ambientList(){const chapter=nextScene()?.capitulo||6;card('Conversas do escritório',d=>{", "function ambientList(dlg){const chapter=nextScene()?.capitulo||6,d=el('div',undefined,'hcj-pausas');", 'pausas 1')
    a = a.replace('{d.close();', '{dlg.close();')
    a = _um(a, "if(!list.length)d.append(el('p','As conversas disponíveis já estão no seu histórico.'));for(const c of list){", "for(const c of list.slice(0,4)){", 'pausas 2')
    a = _um(a, "button(actorName(first.personagem)+' · '+c.id,", "button('💬 '+[...new Set(c.falas.map(l=>l.personagem).filter(p=>p!=='jogador'))].map(p=>actorName(p).split(' ')[0]).join(' e '),", 'pausas 3')
    assert a.rstrip().endswith('});}'), a[-60:]
    a = a.rstrip()[:-4] + "\n if(d.childNodes.length&&state.onboarding==='ready'){d.prepend(el('h3','Pausas'));dlg.append(d);}}"
    t = t[:i] + a + t[f:]
    t = _um(t, "ambientList:()=>ambientList(),", "", 'teste')
    # #14
    i = t.index(" for(const [id,entry]of Object.entries(state.missions)){const def=missionById.get(id);if(def&&!def.parent)body+="); f = t.index(" workspace.innerHTML=body;\n", i) + len(" workspace.innerHTML=body;\n")
    t = t[:i] + LISTA + t[f:]
    t = _um(t, "let selectedMission=null;\n", "let selectedMission=null;\n" + LISTA_FN, 'filtro')
    # barra: a chave do outro andar ganha um ponto
    t = _um(t, "explorar?.classList.toggle('hc-alerta',outroAndar);", "root.dataset.hcOutroAndar=outroAndar?'1':'';explorar?.classList.toggle('hc-alerta',outroAndar);", 'outro andar')
    # #16
    m = "root.hcCampaign.painel=painelComputador;"
    t = _um(t, m, CARREIRA + m, 'carreira')
    t = _um(t, 'placeholder="Use um resultado do seu código"', 'placeholder="Sai do seu código"', 'placeholder')
    # estilos
    return _um(t, "const CSS_CODIGO=`", "{const s=document.createElement('style');s.id='hc-telas-170';s.textContent=" + repr_js(CARTAO_CSS + EXP_CSS) + ";document.head.append(s);}\nconst CSS_CODIGO=`" + TELA_CSS, 'css')


def repr_js(s):
    assert '`' not in s and '${' not in s and '\\' not in s
    return '`' + s + '`'


CARREIRA_TELA = r"""function career(){
 let c=null;try{c=hcCampanhaPai()?.carreira?.();}catch(e){console.warn(e);}
 const cargo=playerProfile()?.careerLevel||'junior',ini=playerName().split(/\s+/).map(s=>s[0]).slice(0,2).join(''),SIT={feito:'Concluído',agora:'Você está aqui',proxima:'Próxima etapa',depois:'Mais adiante'};
 const etapas=[['I','Júnior','Conhecer os dados, tratar problemas simples e conferir resultados com orientação.'],['II','Pleno','Cruzar fontes, investigar divergências e entregar análises com mais autonomia.'],['III','Sênior','Transformar pedidos abertos em análises e sustentar recomendações à empresa.']];
 return pageHead('DESENVOLVIMENTO','Minha carreira','Sua evolução aparece na qualidade do trabalho e na autonomia.')
  +`<section class="panel career-top"><div class="avatar">${esc(ini)}</div><div><div class="eyebrow">SUA JORNADA NA HOOK & COMMIT</div><h2>${esc(playerName())}</h2><p>Analista ${esc(({junior:'júnior',pleno:'pleno',senior:'sênior'})[cargo]||'júnior')} · Equipe de dados</p></div></section>`
  +`<div class="timeline">${etapas.map(([n,nome,txt],i)=>{const v=c?.niveis[i]||{feitas:0,total:0,situacao:i?'depois':'agora'},s=v.situacao;
   return `<section class="panel stage hc-et-${s} ${s==='agora'?'current':''}"><div class="stage-symbol">${s==='feito'?'✓':n}</div><span class="tag ${s==='agora'?'orange':''}">${SIT[s]}</span><h3>${nome}</h3><p>${txt}</p><span class="eyebrow">${s==='feito'||s==='agora'?v.feitas+' de '+v.total+' entregas':v.total+' entregas'}</span></section>`;}).join('')}</div>`
  +`<div class="sectionhead"><h2>Suas competências</h2><span class="hint">Entregas aprovadas que usaram cada uma</span></div>`
  +`<div class="competencies">${(c?.competencias||[]).map(([t,q])=>`<div class="skill"><span class="skill-symbol">${icon('tasks')}</span><div><b>${esc(t)}</b><span>${q?q+(q>1?' entregas':' entrega'):'Ainda sem entrega'}</span></div></div>`).join('')}</div>`
  +`<div class="inline-note">${cargo==='senior'?'Você chegou ao último cargo. Daqui para a frente, cada entrega conta para as decisões da empresa.':'A promoção vem com as entregas do nível e o projeto final. Consultar o manual ou pedir ajuda não reduz seu progresso.'}</div>`;}
"""


def _estacao(t):
    # #16
    i = t.index('function career(){'); f = t.index('\n', i) + 1
    t = t[:i] + CARREIRA_TELA + t[f:]
    # #33 programa Arquivos
    t = _um(t, "['files','Arquivos','folder'],", "", 'nav')
    t = _um(t, "const core=['tasks','hookzap','files','team','career','manual']", "const core=['tasks','hookzap','team','career','manual']", 'menu')
    t = _um(t, "'inbox','files','analysis','sql','log'", "'inbox','analysis','sql','log'", 'icone')
    t = _um(t, "files:['Arquivos','#5f8460'],", "", 'app')
    t = _um(t, "agenda,inbox,hookzap,team,files:fileView,analysis", "agenda,inbox,hookzap,team,analysis", 'tela')
    i = t.index('function fileView(){'); f = t.index('\n', i) + 1
    t = t[:i] + t[f:]
    t = _um(t, "alvo:[ic('inbox'),ic('files')]", "alvo:[ic('inbox')]", 'tour')
    i = t.index("\\n\\nOs anexos e as bases de dados ficam em **Arquivos**"); f = t.index("'", i)
    t = t[:i] + "\\n\\nA tabela que você vai usar já vem dentro da própria tarefa. Não precisa procurar em outro lugar." + t[f:]
    # #35 a engrenagem do computador só abria um texto antigo sobre a estação
    return _um(t, '<button type="button" class="hcd-sbtn" data-hcd-pref title="Preferências">⚙</button>', '', 'preferencias')


def aplicar(h):
    h = hcmod.editar(h, '<script id="hc-131-barra-js">', _barra, 'barra')
    h = hcmod.editar(h, 'function sceneCard(c){', _campanha, 'campanha')
    h = hcmod.editar(h, 'function career(){return pageHead(', _estacao, 'estação')
    h = trocar(h, " people:()=>npcs.map(n=>({name:n.name,", " salaDe:name=>{const n=npcs.find(n=>n.name===name);if(!n)return '';const p=officePoses.get(name)?.anchor||n.placement,r=((n.floor?DATA.upper:groundState).rooms||[]).find(r=>{const [a,b,c,d]=r.bounds;return p.x>a&&p.x<c&&p.z>b&&p.z<d;});return r?.name||'';},   /* [1.7.0] #25 */\n people:()=>npcs.map(n=>({name:n.name,", 'salaDe')
    # Equipe: a ficha da pessoa ganha "Ir conversar" e o aviso de assunto novo
    h = trocar(h, "  const tasks=root.hcTasks?.list().filter(t=>t.npc===c.npc)||[];\n", "  const ir=button('hc-city-ir',root.hcCampaign?.temAssunto?.(c.id)?'Ir conversar · tem assunto novo':'Ir conversar');ir.onclick=()=>{setOpen(false);root.hcCampaign?.irConversar?.(c.id);};detail.append(ir);   /* [1.7.0] #35 */\n  const tasks=root.hcTasks?.list().filter(t=>t.npc===c.npc)||[];\n", 'equipe')
    # a descrição da roupa era anotação de desenho, não assunto da ficha
    h = trocar(h, ",el('p','hc-city-person-style',c.visual));", ");", 'ficha')
    return h
