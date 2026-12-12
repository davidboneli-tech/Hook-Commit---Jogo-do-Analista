"""1.4.1 · correções do teste do David na 1.4.0 (01_documentacao/teste_1.4.0_david.md).
uso como módulo: h = correcoes_141.aplicar(h)   (h = build arquivo único da 1.4.0, com o tour já trocado pelo v141/patch_tour.py)
Etapa 1 · computador e Tarefas
  18  "Abrir tarefa" do quadro "O que fazer agora" abre o pedido novo (antes abria a tarefa anterior, já entregue)
  25/26 tarefa da história com formulário (ex.: "Uma entrega, dois lançamentos"): mostra o editor com a tabela e a tela rola
        até "Entregar análise" (antes a tabela sumia numa linha preta e o botão ficava fora da tela, sem rolar)
  25  pedido da bombona reescrito (o que é cada linha, o que responder)
  23  "Cliente sem cadastro?" reescrito + linha "O que fazer" nas tarefas de Python (qual variável criar, Rodar, Entregar)
  21  com o computador aberto, música, ambiente e efeitos do escritório ficam a 35%
Etapa 2 · barra e configurações
  8/28 barra de ação mais baixa (62 px, era 106); Aéreo/Médio/Perto, sala e troca de andar voltam para a barra,
       no espaço vazio à direita (v141/barra.js); o botão Explorar sai
  9   botão Expediente vira Configurações (volumes + liga/desliga de cada som); o Expediente fica dentro dele
  19  "⏸ Adiar" das conversas vira "✕ Fechar"
  32  a página recarregava sozinha (o 3D caía e o jogo recuperava): o jogo pedia à placa de vídeo um espaço novo
      a cada envio de malha (~60 MB/s, carrinho da diarista, luzes que piscam, bonecos). Agora regrava no mesmo
      espaço quando o tamanho é igual. Se o 3D ainda cair, o jogo anota a hora em localStorage (hc-perda-3d)
Etapa 3 · cenário, jogador e NPCs
  10  o jogador toma café / água: na cafeteira ou no bebedouro ele vira, pega o copo e bebe em pé
  7   bagunça "Até o pleno" da sala do sênior volta a aparecer (a 1.4.0 saiu com o motor de cargo antigo)
  11  porta-retratos com aura amarela e mãozinha; o clique segue abrindo a foto grande
  12  placa do banheiro some enquanto a porta dela está aberta
  14  LEDs automáticos da copiadora só entram se ficarem em cima da máquina (perto da copiadora do térreo
      sobravam dois pontinhos no ar)
  15  Lourdes de 100 para 101 de altura
Etapa 4 · memória
  4/20 movimentos eventuais dos NPCs num espaço de 40 MB (era 80); os pacotes de dados saem da página depois
       digitar, parado e andar guardam 1 quadro de cada 2 (−63 MB; aprovado pelo David em 10/12)
       de lidos (computador_120/dividir.py)
Pente fino (11/12)
  5   e-mail antigo do projeto de varejo sai da Caixa de entrada (o projeto da Renata da campanha continua)
  5b  e-mail da Helena sem o botão da demanda antiga; ela também sai da agenda
  —   botão Tarefas da barra mostra o "O que fazer agora", o nível e as entregas (a agenda antiga ficava sempre vazia)
  painel Saída/Tabela divide a altura com o editor (gráficos e opções A/B/C cortados em 170 px fixos)
Cada troca confere quantas vezes o trecho aparece e para se não bater (hcmod.trocar)."""
from hcmod import trocar, editar, bruto

CSS_ESTACAO = r"""<style id="hc-141">
/* [1.4.1] o painel Saída/Tabela tinha 170 px fixos e cortava gráficos e as opções A/B/C (achado do pente fino, aprovado pelo David em 11/12):
   agora divide a altura com o editor, nunca menor que 170 px (telas pequenas ficam como antes) */
.hcv-modo .hcv-ed,.hcv-modo .hcv-tab{flex:1 1 0;min-height:72px}
.hcv-modo .hcv-painel{flex:1 1 0;height:auto;min-height:170px;max-height:440px}
/* [1.4.1] tarefa com formulário (missão da história): editor com altura própria e a tela rola até o botão de entregar */
.hcv-form .hcv{height:clamp(min(430px,62vh),50vh,620px);   /* [1.4.1] cresce em tela grande (aprovado pelo David em 11/12); em tela pequena fica como antes */
margin:6px 0 4px;grid-template-columns:48px 220px minmax(0,1fr);grid-template-rows:minmax(0,1fr) auto}
.hcv-form .hcv.sem-exp{grid-template-columns:48px minmax(0,1fr)}
/* [1.4.1] #26 nas tarefas SQL com formulário o editor tinha 340 px fixos e espremia a Saída/Tabela (só as abas apareciam) */
.hcv-form .hcv-corpo{flex:1 1 0;min-height:120px;display:flex;flex-direction:column;overflow:hidden}   /* sem isso o painel tomava o espaço do editor */
.hcv-form .hcv-ed{height:auto;flex:1 1 0;resize:none;min-height:120px}
.hcv-form .hcv-painel{flex:1 1 0;height:auto;min-height:170px}
.hcv-form .hc-tarefa-etapa{margin-top:14px!important}
.hcv-form #hc-campaign-answer .hc-campaign-toolbar{position:sticky;bottom:0;background:#f4f1ea;padding:10px 0;z-index:2}
/* [1.4.1] "O que fazer" nas tarefas de Python */
.hc-ex-passo{display:block;margin-top:6px;padding:6px 10px;border-radius:8px;background:#fff4dc;border:1px solid #f0d58a;color:#3b2a05;line-height:1.45}
.hc-ex-passo code{background:#f3e6c4;border-radius:4px;padding:0 4px}
.hcv-modo .hcv-faixa{max-height:150px;flex:none}   /* a faixa do pedido não encolhe e mostra a dica */
.hcd-badge[hidden]{display:none!important}   /* [1.4.1] #31 o ícone Tarefas mostrava um "0" vermelho */
</style>
"""


def etapa1(h):
    # 18 · "Abrir tarefa" com pedido novo: aceita e abre ESTE pedido (antes voltava à tarefa que estava selecionada)
    h = trocar(h, "if(a.tipo==='nova'||a.tipo==='integracao')return 'tasks';",
               "if(a.tipo==='integracao'){selectedMission=null;return 'tasks';}"
               "if(a.tipo==='nova'){selectedMission=null;const e=exercicioDisponivel();if(e&&e.canal!=='pessoal'){transaction(()=>{(state.flags??={}).zapLidos??={};state.flags.zapLidos[e.id]=true;});aceitarExercicio(e);selectedMission=e.id;}return 'tasks';}   /* [1.4.1] #18 */",
               '18 abrir tarefa nova')

    # 25/26 · nome da tabela na aba do editor (registros.csv, não "Dados.csv")
    h = trocar(h, "<div class=\"hc-tarefa-dados\"><strong>Dados</strong>'+table(selected.columns,selected.rows)",
               "<div class=\"hc-tarefa-dados\"><strong>Tabela '+esc(tabelaDaTarefa(selected).nome)+'</strong>'+table(selected.columns,selected.rows)",
               '25 nome da tabela')
    # 25/26 · tela com formulário não trava a rolagem (o modo "editor ocupa a janela" é só das tarefas de Python/SQL)
    h = trocar(h, "ws.classList.add('hcv-modo');",
               "ws.classList.add(ws.querySelector('#hc-campaign-answer')?'hcv-form':'hcv-modo');   /* [1.4.1] #26 */",
               '26 modo formulário')
    h = trocar(h, "if(!ws.querySelector('.hcv'))ws.classList.remove('hcv-modo');",
               "if(!ws.querySelector('.hcv'))ws.classList.remove('hcv-modo','hcv-form');",
               '26 modo formulário (refazer)')
    h = editar(h, 'hc-desk-v120', lambda t: t[:t.rfind('</body>')] + CSS_ESTACAO + t[t.rfind('</body>'):], 'css 1.4.1 na estação')

    # 25 · pedido da bombona mais claro
    h = trocar(h, "'Confira as bombonas efetivamente entregues. O lançamento de arquivamento repete o comprovante AG-17. Preserve o comprovante original e explique a correção.'",
               "'Na tabela registros estão os lançamentos da água desta semana. O Caio lançou o comprovante AG-17 duas vezes: na entrega e de novo quando guardou o papel (a linha com ação \"arquivo\"). Olhe a tabela ou consulte com código e responda: quantas entregas aconteceram de verdade, quantas bombonas chegaram no total e qual comprovante ficou repetido. Na conclusão, explique em poucas palavras o que estava errado e que a linha da entrega original continua valendo.'",
               '25 pedido da bombona')

    # 23 · "Cliente sem cadastro?" mais claro
    h = trocar(h, "'Às vezes a nota chega com o cliente \"sem cadastro\", cada hora escrito de um jeito. Preciso de uma resposta verdadeiro ou falso: esse cliente está sem cadastro? Cuidado com espaço e maiúscula.'",
               "'Quando a nota chega sem cliente cadastrado, o sistema escreve \"sem cadastro\" no lugar do nome, mas cada vez de um jeito: com espaço sobrando, em maiúscula ou em minúscula. Preciso que o código responda True (sim, está sem cadastro) ou False (não, tem cadastro) para o cliente desta nota. Limpe o texto antes de comparar.'",
               '23 cliente sem cadastro')
    # 23 · "O que fazer" nas tarefas de Python com saída: qual variável falta criar
    PASSO = (r"""   /* [1.4.1] #23 o que fazer: a variável que falta criar */
 if(def.tipo==='saida'&&!def.formato){const vs=[...String(def.modelo||'').matchAll(/\{(\w+)/g)].map(m=>m[1]).filter((v,i,a)=>a.indexOf(v)===i&&!new RegExp('(^|\\n)\\s*'+v+'\\s*=').test(String(def.dados||'')));"""
             r"""const lac=String(def.modelo||'').includes('___'),fim=' Depois clique em <b>▶ Rodar</b> e em <b>Entregar</b>.';if(h.endsWith('</div>'))h=h.slice(0,-6)+'<span class="hc-ex-passo">👉 <b>O que fazer:</b> '+(lac?'troque cada <code>___</code> do editor pelo que falta.':(vs.length?'crie '+(vs.length>1?'as variáveis ':'a variável ')+vs.map(v=>'<code>'+esc(v)+'</code>').join(', ')+' e escreva embaixo':'escreva embaixo')+' o print igual ao modelo.')+fim+'</span></div>';}
""")
    h = trocar(h, " if(def.id===EXERCICIOS[0].id)h+='<p class=\"hc-ex-helena\">",
               PASSO + " if(def.id===EXERCICIOS[0].id)h+='<p class=\"hc-ex-helena\">", '23 o que fazer')

    # 21 · computador aberto: música a 35%
    h = trocar(h, "const alvoVol=document.hidden?0:gv*(alvo==='ambiente'?.8:1);",
               "const pcAb=(o=>!!o&&!o.hidden&&getComputedStyle(o).display!=='none')(document.querySelector('.hc-computer-overlay')),alvoVol=document.hidden?0:gv*(alvo==='ambiente'?.8:1)*(pcAb?.35:1);   /* [1.4.1] #21 */",
               '21 música baixa no computador')
    # 21 · computador aberto: ambiente e efeitos do escritório a 35% (ganho mestre)
    h = trocar(h, "root.hcSom={tocar:somTocar,volumes:somVolumes,",
               "/* [1.4.1] #21 com o computador aberto o escritório fica mais baixo (35%) */\n"
               "setInterval(()=>{if(!SOM.mestre||!SOM.ctx)return;const o=document.querySelector('.hc-computer-overlay'),ab=!!o&&!o.hidden&&getComputedStyle(o).display!=='none';SOM.mestre.gain.setTargetAtTime(ab?.35:1,SOM.ctx.currentTime,.25);},500);\n"
               "root.hcSom={tocar:somTocar,volumes:somVolumes,", '21 escritório baixo no computador')

    # 24 · conversa que virou tarefa não reabre as respostas (antes dava para escolher de novo e somar afinidade outra vez)
    h = trocar(h, "function hcIrAoComputador(){",
               "/* [1.4.1] #24 cena com tarefa aceita e ainda não entregue: a conversa fica travada até a entrega */\n"
               "function hcCenaEmAndamento(c){const id=c?.missao_semantica;return !!id&&!!state.missions[id]&&!missionDone(state,id,root.hcTasks.history());}\n"
               "function hcAvisoEmAndamento(c){speak([{personagem:'helena',expressao:'neutro',texto:'Essa conversa já virou tarefa, {jogador}: “'+(missionById.get(c.missao_semantica)?.title||c.titulo)+'” está em andamento no seu computador. Entregue por lá e depois a gente continua daqui.'}],{title:c.titulo,choices:[{id:'pc',texto:'💻 Ir para o computador'}],onchoice:()=>{closeDialogue();hcIrAoComputador();}});}\n"
               "function hcIrAoComputador(){", '24 funções')
    h = trocar(h, " speak(lines,{cursor:Math.min(state.cursor[c.id]||0,lines.length-1),title:c.titulo,scene:c.id,",
               " if(c.missao_semantica&&(state.choices[c.id]!==undefined||state.missions[c.missao_semantica])){   /* [1.4.1] #24 já respondida: não reabre as escolhas */\n"
               "  if(!state.missions[c.missao_semantica]){offerTask(c);return;}\n"
               "  if(!missionDone(state,c.missao_semantica,root.hcTasks.history())){hcAvisoEmAndamento(c);return;}\n"
               "  const quem=c.falas.find(l=>NPC_KEYS[l.personagem])?.personagem||'helena';speak([{personagem:quem,expressao:'sorrindo',texto:'Vi a sua entrega, {jogador}. Ficou certinho, valeu!'}],{title:c.titulo,onfinish:finish});return;}\n"
               " speak(lines,{cursor:Math.min(state.cursor[c.id]||0,lines.length-1),title:c.titulo,scene:c.id,", '24 playScene')
    h = trocar(h, "const c=availableScene();if(c){const id=c.falas[0]?.personagem||'helena',b=button('',()=>sceneCard(c));",
               "const c=availableScene();if(c&&!hcCenaEmAndamento(c)){const id=c.falas[0]?.personagem||'helena',b=button('',()=>sceneCard(c));", '24 painel lateral')
    h = trocar(h, "const c=availableScene();if(c)d.append(button('Continuar história',()=>{d.close();sceneCard(c);}));",
               "const c=availableScene();if(c&&!hcCenaEmAndamento(c))d.append(button('Continuar história',()=>{d.close();sceneCard(c);}));", '24 expediente')

    # 13 · "Ir para o computador" a partir do 2º andar: desce a escada e vai até a mesa (antes clicava num botão desativado)
    h = trocar(h, "function officeTick(dt){",
               "let hcMesaPend=false;   /* [1.4.1] #13 ir até a mesa depois de descer a escada */\n"
               "function officeTick(dt){\n  if(hcMesaPend&&!floorTrip&&currentFloor===0&&state==='floor'){hcMesaPend=false;chooseDesk();}", '13 tick')
    h = trocar(h, "desk:()=>{if(currentFloor!==0)return false;",
               "irMesa:()=>{if(state==='work')return true;if(currentFloor===1){if(state!=='floor')return false;hcMesaPend=true;if(!floorTrip&&!requestFloorChange()){hcMesaPend=false;return false;}return true;}if(state==='floor'){chooseDesk();return true;}return false;},   /* [1.4.1] #13 */\n"
               " desk:()=>{if(currentFloor!==0)return false;", '13 api')
    h = trocar(h, "document.getElementById('hc-desk')?.click();toast('Indo para a sua mesa.');let n=0;const t=setInterval(()=>{n++;const b=pc();if(b&&!b.disabled){clearInterval(t);b.click();}else if(n>100)clearInterval(t);},300);",
               "if(!root.hcOffice.irMesa?.())document.getElementById('hc-desk')?.click();toast('Indo para a sua mesa.');let n=0;const t=setInterval(()=>{n++;const b=pc();if(b&&!b.disabled&&root.hcOffice.player?.().atDesk){clearInterval(t);b.click();}else if(n>400)clearInterval(t);},300);   /* [1.4.1] #13 */",
               '13 ir para o computador')

    # 29 (achado no teste) · depois de uma entrega aprovada a janela Tarefas voltava em branco ao abrir o computador
    h = trocar(h, "function fecharComputador(){",
               "function fecharComputador(){try{const w=workspaceDoc?.defaultView,c=w?.document.getElementById('content');if(workspace?.hidden&&c?.hidden)w.hcDesk?.fechar();}catch{}   /* [1.4.1] #29 não deixa a janela Tarefas vazia aberta */\n",
               '29 janela Tarefas vazia')

    # 30 (achado no teste) · pedido aberto pelo "Abrir tarefa" continuava "não lido" no HookZap (o número só crescia)
    h = trocar(h, "window.hcZapAviso=(contato,texto)=>{",
               "window.hcZapLido=c=>{try{zapEngine.markRead(c);zapBadge();}catch{}};   /* [1.4.1] #30 a campanha marca como lida a conversa do pedido aceito */\n"
               "window.hcZapAviso=(contato,texto)=>{", '30 hookzap lido (estação)')
    h = trocar(h, "function aceitarExercicio(e){transaction(()=>{",
               "function aceitarExercicio(e){try{workspaceDoc?.defaultView?.hcZapLido?.(e.owner);}catch{}   /* [1.4.1] #30 */\n transaction(()=>{",
               '30 hookzap lido (campanha)')
    return h


SONS_INI = "(window.hcSonsOff??=(()=>{try{return new Set(JSON.parse(localStorage.getItem('hc-sons-desligados')||'[]'));}catch{return new Set();}})())"
# grupo de cada som do escritório (o que não está aqui cai em "outros")
SONS_GRUPO = "{ambiente:'burburinho',servidor:'servidor',teclado1:'teclado',teclado2:'teclado',teclado3:'teclado',clique1:'teclado',clique2:'teclado',passos:'passos',cadeira:'passos',porta:'portas',hookzap:'celular',celular:'celular',cafeteira:'copa',gole:'copa',bebedouro:'copa',torneira:'copa',impressora:'maquinas',xerox:'maquinas',fax:'maquinas',modem:'maquinas'}"
ENGRENAGEM = '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'


def etapa2(h):
    import os
    # 8/28 · barra mais baixa com vistas, sala e andar no espaço da direita
    js = open(os.path.join(os.path.dirname(__file__), 'barra.js'), encoding='utf-8').read()
    i = h.rfind('</body>'); assert i > 0
    h = ''.join((h[:i], '<script id="hc-barra-141-js">', bruto(js), '</script>\n', h[i:]))
    h = trocar(h, "root.querySelector('#hc-floor').textContent=currentFloor?'Descer ao térreo':'Subir ao segundo andar';",
               "root.querySelector('#hc-floor').textContent=currentFloor?'↓ Térreo':'↑ 2º andar';", '28 rótulo curto do andar', n=2)

    # 9 · Expediente -> Configurações
    h = trocar(h, "const launcher=button('Expediente',()=>openJournal());",
               "const launcher=button('Configurações',()=>settings());   /* [1.4.1] #9 o Expediente fica dentro das Configurações */", '9 botão')
    h = trocar(h, "['.hc-campaign-launch','Expediente','<circle cx=\"12\" cy=\"12\" r=\"8\"/><path d=\"M12 7v5l3 2\"/>']",
               "['.hc-campaign-launch','Configurações','" + ENGRENAGEM + "']", '9 ícone')
    h = trocar(h, "function settings(){card('Preferências do expediente',d=>{",
               "function settings(){card('Configurações',d=>{\n d.append(button('📋 Expediente: história, conversas e pausas',()=>{d.close();openJournal();}));   /* [1.4.1] #9 */", '9 título')
    h = trocar(h, " d.append(button('Ouvir aviso',()=>tone('alarm')));\n d.append(el('p','Sons do escritório: burburinho, teclado, passos, portas, café, xerox e HookZap. Música de seleção e de ambiente com volume próprio. As informações continuam disponíveis com o som desligado.'));",
               " /* [1.4.1] #9 liga/desliga de cada som (fica neste computador, fora do save) */\n"
               " {const off=" + SONS_INI + ",box=el('div',undefined,'hc-sons-lista');box.append(el('strong','Sons ligados'));"
               "for(const [k,rot] of [['musica','Música de fundo'],['burburinho','Burburinho do escritório'],['servidor','Servidor'],['teclado','Teclado e cliques'],['passos','Passos e cadeira'],['portas','Portas'],['celular','HookZap e celular'],['copa','Copa: café, bebedouro e torneira'],['maquinas','Impressora, xerox, fax e modem'],['avisos','Bipes de aviso e de promoção'],['outros','Outros sons do cenário']]){"
               "const row=el('label'),input=el('input');input.type='checkbox';input.checked=!off.has(k);input.onchange=()=>{if(input.checked)off.delete(k);else off.add(k);try{localStorage.setItem('hc-sons-desligados',JSON.stringify([...off]));}catch{}};row.append(input,document.createTextNode(rot));box.append(row);}"
               "d.append(box);}\n"
               " d.append(button('Ouvir aviso',()=>tone('alarm')));\n"
               " d.append(el('p','As informações continuam na tela com o som desligado.'));", '9 sons na tela')
    # música
    h = trocar(h, "*(pcAb?.35:1);", "*(pcAb?.35:1)*(" + SONS_INI + ".has('musica')?0:1);", '9 música')
    # bipes e promoção
    h = trocar(h, "function tone(kind='click'){",
               "function tone(kind='click'){if(" + SONS_INI + ".has('avisos'))return;", '9 bipes')
    h = trocar(h, "if(nivel&&vol>0&&!document.hidden){",
               "if(nivel&&vol>0&&!document.hidden&&!" + SONS_INI + ".has('avisos')){", '9 promoção')
    h = trocar(h, "function zapSom(){", "function zapSom(){if(" + SONS_INI + ".has('celular'))return;", '9 hookzap')
    # sons do escritório (efeitos e loops)
    h = trocar(h, "function somTocar(nome,o={}){",
               "function hcSomDesl(n){const G=" + SONS_GRUPO + ";return !!n&&" + SONS_INI + ".has(G[n]||'outros');}   /* [1.4.1] #9 */\n"
               "function somTocar(nome,o={}){if(hcSomDesl(nome))return;", '9 efeitos')
    h = trocar(h, "function somLoop(id,nome,ligado,o={}){",
               "function somLoop(id,nome,ligado,o={}){if(ligado&&hcSomDesl(nome))ligado=false;", '9 loops')

    # 32 · placa de vídeo: regrava no mesmo espaço em vez de pedir espaço novo a cada quadro
    h = trocar(h, "const gl=canvas.getContext('webgl',{antialias:true,alpha:false});if(!gl)throw Error('3D indisponível neste navegador.');",
               "const gl=canvas.getContext('webgl',{antialias:true,alpha:false});if(!gl)throw Error('3D indisponível neste navegador.');\n"
               "/* [1.4.1] #32 a página recarregava sozinha: o 3D caía porque cada envio de malha pedia espaço novo na placa de vídeo\n"
               "   (carrinho da diarista, luzes que piscam e bonecos, ~60 MB/s). Mesmo tamanho -> regrava no mesmo espaço (bufferSubData);\n"
               "   buffer que muda sempre passa a ser DYNAMIC_DRAW. Só ARRAY_BUFFER (o jogo não usa VAO). */\n"
               "{const tam=new WeakMap(),vezes=new WeakMap(),bd=gl.bufferData.bind(gl),bs=gl.bufferSubData.bind(gl),bb=gl.bindBuffer.bind(gl);let atual=null;\n"
               " gl.bindBuffer=(alvo,b)=>{if(alvo===gl.ARRAY_BUFFER)atual=b;return bb(alvo,b);};\n"
               " gl.bufferData=(alvo,d,uso)=>{if(alvo!==gl.ARRAY_BUFFER||!atual)return bd(alvo,d,uso);\n"
               "  if(typeof d==='number'||!d){tam.set(atual,-1);return bd(alvo,d,uso);}\n"
               "  const n=d.byteLength,v=(vezes.get(atual)||0)+1;vezes.set(atual,v);\n"
               "  if(tam.get(atual)===n){bs(alvo,0,d);return;}\n"
               "  tam.set(atual,n);return bd(alvo,d,v>2?gl.DYNAMIC_DRAW:uso);};}\n",
               '32 buffers da placa de vídeo')
    h = trocar(h, "function recuperar(){\n   if(recuperando)return;recuperando=true;",
               "function recuperar(){\n   if(recuperando)return;recuperando=true;try{localStorage.setItem('hc-perda-3d',JSON.stringify({quando:new Date().toLocaleString('pt-BR'),andar:document.getElementById('hc-floor')?.textContent||'',memoria:Math.round((performance.memory?.usedJSHeapSize||0)/1e6)+' MB'}));}catch{}   /* [1.4.1] #32 */",
               '32 anota a perda do 3D')

    # 19 · Adiar -> Fechar
    h = trocar(h, "controls.append(button('⏸ Adiar',()=>closeDialogue()));",
               "controls.append(button('✕ Fechar',()=>closeDialogue()));   /* [1.4.1] #19 */", '19 fechar')
    return h


def etapa3(h):
    # 15 · Lourdes um pouco maior: altura 0,9988 (≈100) -> 1,01 (101)
    h = trocar(h, '"Diarista":{"x":14.55,"y":0,"z":7.6,"giro":-90,"aparencia":{"sex":"female","model":"female_tank","height":0.9988317757009346',
               '"Diarista":{"x":14.55,"y":0,"z":7.6,"giro":-90,"aparencia":{"sex":"female","model":"female_tank","height":1.01',
               '15 escala da Lourdes')

    # 11 · porta-retratos com aura amarela e mãozinha (o clique continua abrindo a foto grande)
    h = trocar(h, "const caf=auraCafeteira();if(caf)cand.push(caf);",
               "const caf=auraCafeteira();if(caf)cand.push(caf);"
               "try{for(const f of HC_FOTOS){if(f.andar!==currentFloor)continue;const q=hcFotoDe(f),pf=hcFotoPeca(f);if(!q||q.nada||!pf||pf.deleted)continue;"
               "const c=auraCaixaPeca(pf);cand.push({nome:'Porta-retrato',...c,y1:Math.max(c.y1,c.y0+.12)});}}catch{}   /* [1.4.1] #11 */",
               '11 aura do porta-retrato')
    # o clique no porta-retrato não leva o jogador até lá: segue para a foto grande (hcFotoClique)
    h = trocar(h, "if(al0&&al0.tipo==='objeto'&&al0.nome!=='Porta'){",
               "if(al0&&al0.tipo==='objeto'&&al0.nome!=='Porta'&&al0.nome!=='Porta-retrato'){", '11 clique 1')
    h = trocar(h, "const al=root.hcAura?.alvoEm?.(p.x,p.y);if(!al||al.nome==='Porta')return;",
               "const al=root.hcAura?.alvoEm?.(p.x,p.y);if(!al||al.nome==='Porta'||al.nome==='Porta-retrato')return;", '11 clique 2')

    # 12 · placa do banheiro some enquanto a porta em que ela está presa estiver aberta
    h = trocar(h, "function drawCopies(){",
               "/* [1.4.1] #12 placa presa na porta: some com a porta aberta (antes ficava parada no ar) */\n"
               "function hcPlacaPortaAberta(p){if(editState.on||!/^placa/i.test(p.name||''))return false;const x=p.cx+(p.dx||0),z=p.cz+(p.dz||0);"
               "for(const r of officeDoorSpecs[currentFloor]||[]){const q=r.p;if(r.value>.03&&Math.abs(q.cx+(q.dx||0)-x)<.45&&Math.abs(q.cz+(q.dz||0)-z)<.3)return true;}return false;}\n"
               "function drawCopies(){", '12 placa (função)')
    h = trocar(h, "!hcAndarDesenha(p)&&!hcGavetaDesenha(p)){",
               "!hcAndarDesenha(p)&&!hcGavetaDesenha(p)&&!hcPlacaPortaAberta(p)){", '12 placa (desenho)')

    # 14 · LEDs automáticos da copiadora/impressora: só onde caem em cima da máquina (perto da copiadora do térreo
    #      ficavam dois pontinhos soltos no ar, verde e laranja)
    h = trocar(h, "else if(tipo==='impressora'){const larg=a1-a0;out.push({p:pos(a1-larg*.12,y1-.035),cor:[.1,1,.3],fase:0,velo:0,modo:'fixo',h:.006},{p:pos(a1-larg*.2,y1-.035),cor:[1,.6,.05],fase:Math.random()*6,velo:1.3,modo:'pisca',h:.006});}",
               "else if(tipo==='impressora'){const larg=a1-a0;   /* [1.4.1] #14 o LED só entra se estiver colado na superfície da máquina */\n"
               "   const naPeca=q=>{for(let o=0;o+17<m.length;o+=18){const A=[m[o],m[o+1],m[o+2]],u=[m[o+6]-A[0],m[o+7]-A[1],m[o+8]-A[2]],w=[m[o+12]-A[0],m[o+13]-A[1],m[o+14]-A[2]],"
               "n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],L=Math.hypot(...n);if(L<1e-9)continue;"
               "const d=[q[0]-A[0],q[1]-A[1],q[2]-A[2]],h=(d[0]*n[0]+d[1]*n[1]+d[2]*n[2])/L;if(Math.abs(h)>.02)continue;"
               "const P=[d[0]-n[0]/L*h,d[1]-n[1]/L*h,d[2]-n[2]/L*h],uu=u[0]*u[0]+u[1]*u[1]+u[2]*u[2],uw=u[0]*w[0]+u[1]*w[1]+u[2]*w[2],ww=w[0]*w[0]+w[1]*w[1]+w[2]*w[2],"
               "pu=P[0]*u[0]+P[1]*u[1]+P[2]*u[2],pw=P[0]*w[0]+P[1]*w[1]+P[2]*w[2],den=uu*ww-uw*uw;if(Math.abs(den)<1e-12)continue;"
               "const s=(ww*pu-uw*pw)/den,t=(uu*pw-uw*pu)/den;if(s>=-.05&&t>=-.05&&s+t<=1.05)return true;}return false;};\n"
               "   for(const l of [{p:pos(a1-larg*.12,y1-.035),cor:[.1,1,.3],fase:0,velo:0,modo:'fixo',h:.006},{p:pos(a1-larg*.2,y1-.035),cor:[1,.6,.05],fase:Math.random()*6,velo:1.3,modo:'pisca',h:.006}])if(naPeca(l.p))out.push(l);}",
               '14 LEDs da copiadora')

    # 7 · sala do sênior: a bagunça marcada "Até o pleno" no editor (31 peças: caixas, lixeira...) não aparecia.
    #     A 1.4.0 saiu com o motor de cargo antigo (só júnior/pleno/sênior) e a sala escondia tudo até a promoção.
    h = trocar(h, "if(p&&['junior','pleno','senior'].includes(cv))p.cargo=cv;}",
               "if(p&&['junior','ate_pleno','pleno','senior'].includes(cv))p.cargo=cv;}   /* [1.4.1] #7 */", '7 lê ate_pleno')
    h = trocar(h, "function cargoVisivel(c,l){return !c||(c==='junior'?l==='junior':c==='pleno'?l!=='junior':c==='senior'?l==='senior':true);}",
               "function cargoVisivel(c,l){return !c||(c==='junior'?l==='junior':c==='ate_pleno'?l!=='senior':c==='pleno'?l!=='junior':c==='senior'?l==='senior':true);}   /* [1.4.1] #7 */",
               '7 cargoVisivel')
    h = trocar(h, "for(const p of salaSeniorPecas()){if(mostrar){",
               "for(const p of salaSeniorPecas()){if(p.cargo==='ate_pleno'){if(p.ocultoSenior){p.ocultoSenior=false;p.deleted=false;applyPiece(F,p);mexeu=true;}continue;}   /* [1.4.1] #7 a bagunça segue o cargo, não a sala */\n  if(mostrar){",
               '7 sala do sênior')
    h = trocar(h, "if(mexeu&&!semGL)refreshGL(SALA_SENIOR.andar);}",
               "if(mexeu&&!semGL)refreshGL(SALA_SENIOR.andar);try{cargoAplicar(semGL);}catch{}}", '7 reaplica cargo')

    # 10 · o JOGADOR toma café / água: clicar na cafeteira ou no bebedouro antes só mostrava um aviso.
    #      Agora ele vira para a máquina e bebe em pé (drink_pe, feito na 1.4.1 com orq_beber_141.py) com o copo na mão esquerda
    #      (o mesmo jeito da gaveta: o movimento carrega sob demanda; se faltar, fica parado e o aviso aparece igual).
    h = trocar(h, "fim=()=>toast(TEXTO_OBJETO[al.nome]||al.nome+': nada para fazer agora.');",
               "fim=()=>{if(al.nome==='Cafeteira'||al.nome==='Bebedouro')globalThis.__hcJogBeber={tipo:al.nome,x:al.pos.x,z:al.pos.z,t0:-1};"
               "toast(TEXTO_OBJETO[al.nome]||al.nome+': nada para fazer agora.');};   /* [1.4.1] #10 */", '10 jogador bebe (clique)')
    h = trocar(h, "function renderSelectedPlayer(){",
               "/* [1.4.1] #10 jogador na cafeteira / bebedouro: vira e bebe em pé (drink_pe, copo na mão esquerda) */\n"
               "function hcJogBeberPose(body){const B=globalThis.__hcJogBeber;if(!B)return null;\n"
               " if(editState.on||path.length||state!=='floor'){globalThis.__hcJogBeber=null;return null;}\n"
               " if(B.t0<0){B.t0=npcTime;B.ult=npcTime;B.ang=Math.atan2(B.x-pos.x,B.z-pos.z);}\n"
               " const dt=Math.min(.1,Math.max(0,npcTime-B.ult));B.ult=npcTime;\n"
               " const ok=body.carregar?body.carregar('drink_pe'):!!body.clips?.drink_pe;\n"
               " if(!B.virou){if(rotateTo(B.ang,dt)){B.virou=true;B.t1=npcTime;}return null;}\n"
               " const t=npcTime-B.t1;if(!ok){if(t>4)globalThis.__hcJogBeber=null;return {clip:'idle',time:idleTime};}\n"
               " const BEBE=Math.min(5,body.clips.drink_pe?.duration||5)-.05;\n"
               " if(t<BEBE){B.copo=true;return {clip:'drink_pe',time:t};}\n"
               " globalThis.__hcJogBeber=null;return null;}\n"
               "function hcJogCopo(pose){const B=globalThis.__hcJogBeber,m=pose?.maoE||pose?.hand;if(!B?.copo||!m)return;\n"
               " const it=HC_CATALOG_BY_ID.get(B.tipo==='Bebedouro'?'new39-2':'asset-208');if(!it?.base)return;limpezaGpu['jog-copo']||(limpezaGpu['jog-copo']={});\n"
               " const F=[Math.sin(angle),0,Math.cos(angle)],R=[Math.cos(angle),0,-Math.sin(angle)];   /* a trilha da mão esquerda passa no pulso: o copo sobe 7 cm, vai 3 cm para a frente e 5 cm para dentro, para ficar na palma */\n"
               " desenharObjeto('jog-copo',it.base,{x:m.x+F[0]*.03-R[0]*.05,y:m.y+.07,z:m.z+F[2]*.03-R[2]*.05},[0,1,0],[Math.sin(angle),0,Math.cos(angle)]);}\n"
               "function renderSelectedPlayer(){", '10 jogador bebe (pose)')
    h = trocar(h, "{const g=hcJogGavPose(body);if(g){clip=g.clip;time=g.time;anchor={x:pos.x,z:pos.z,angle};}}",
               "{const g=hcJogGavPose(body);if(g){clip=g.clip;time=g.time;anchor={x:pos.x,z:pos.z,angle};}}"
               "{const b=hcJogBeberPose(body);if(b){clip=b.clip;time=b.time;anchor={x:pos.x,z:pos.z,angle};}}", '10 jogador bebe (clipe)')
    h = trocar(h, "drawNpcIndexed(body,pose,texture);gl.uniform1f(useTextureLoc,0);return true;",
               "drawNpcIndexed(body,pose,texture);gl.uniform1f(useTextureLoc,0);globalThis.__hcJogPose=globalThis.__hcJogBeber?.copo?pose:null;return true;",
               '10 jogador bebe (guarda a pose)')
    # o copo é desenhado junto com os objetos na mão dos NPCs (depois de todos os corpos); no meio do corpo ele não aparecia
    h = trocar(h, "renderNpcs();desenharVida();hcDesenharMaos();",
               "renderNpcs();desenharVida();hcDesenharMaos();try{hcJogCopo(globalThis.__hcJogPose);}catch{}globalThis.__hcJogPose=null;",
               '10 jogador bebe (copo)')
    h = vida_ponto_conversa(h)
    return h


def vida_ponto_conversa(h):
    """Editor v46 (aba Vida): David escolhe no chão onde a pessoa para para conversar com o colega.
    No perfil, o destino 'colega:<nome>' ganha um 3º item {x,z,andar}. Sem ele, continua o automático
    (um dos 4 lados livres perto da mesa do colega). Se o ponto escolhido estiver ocupado ou sem caminho,
    também cai no automático."""
    h = trocar(h, "return {tipo:'colega',andar:c.floor||0,colega:c.name};}",
               "const ce=lista.find(x=>x[0]===esc),cp=ce&&ce[2]&&!Array.isArray(ce[2])&&Number.isFinite(ce[2].x)&&Number.isFinite(ce[2].z)?ce[2]:null;"
               "return {tipo:'colega',andar:c.floor||0,colega:c.name,ponto:cp&&(cp.andar==null||cp.andar===(c.floor||0))?{x:cp.x,z:cp.z}:null};}",
               'vida ponto da conversa (destino)')
    h = trocar(h, "const q=d.andar===currentFloor?cands.find(q=>free(q.x,q.z,'office')&&route(origem,q,'office')):cands[0];if(!q)return null;return {tipo:'colega'",
               "if(d.ponto)cands.unshift({x:d.ponto.x,z:d.ponto.z});   /* [1.4.1] ponto escolhido no editor vem primeiro */\n"
               "  const q=d.andar===currentFloor?cands.find(q=>free(q.x,q.z,'office')&&route(origem,q,'office')):cands[0];if(!q)return null;return {tipo:'colega'",
               'vida ponto da conversa (lugar)')
    return h


def etapa4(h):
    # 4/20 · memória: os movimentos eventuais dos NPCs (celular, café em pé, xerox, procurar) dividem um espaço de
    #        40 MB (era 80). Os mais antigos saem e voltam a carregar se forem usados de novo. Digitar, parado e
    #        andar continuam sempre carregados. (A outra parte da correção está no computador_120/dividir.py.)
    #        O módulo npc-models fica em __hcEmbeddedModules (JSON com "game/npc-models.mjs":"data:...;base64,..."),
    #        onde o hcmod.trocar não entra; aqui ele é aberto, trocado e recodificado no mesmo lugar.
    import re, base64
    m = list(re.finditer(r'"game/npc-models\.mjs":"(data:text/javascript;base64,)([A-Za-z0-9+/=]+)"', h))
    assert len(m) == 1, ('4 módulo npc-models', len(m))
    t = base64.b64decode(m[0].group(2)).decode('utf-8')
    a = "fila:[],limite:80e6,"
    assert t.count(a) == 1, ('4 limite dos movimentos', t.count(a))
    t = t.replace(a, "fila:[],limite:40e6,   /* [1.4.1] #4 memória */")
    # 4 · aprovado pelo David em 10/12/2026 (vídeo em 01_documentacao/comparacao_quadros_1.4.1): digitar, parado e andar guardam metade dos quadros (15 por segundo em vez de 30).
    #     O jogo já preenche o meio entre dois quadros na hora de mostrar. Para comparar na mesma build:
    #     localStorage 'hc-quadros' = 'todos' volta a guardar todos os quadros (recarregar a página).
    a = "clips[id]={...c,values};if(FIXAS.has(id))"
    assert t.count(a) == 1, ('4 meio quadro', t.count(a))
    t = t.replace(a, "clips[id]=hcMeioQuadro(id,{...c,values},stride);if(FIXAS.has(id))")
    MEIO = r"""/* [1.4.1] #4 memória: nos movimentos fixos fica 1 quadro de cada 2; a interpolação do update() preenche o meio.
   O último quadro sempre fica, para o fim do movimento não mudar. localStorage hc-quadros=todos desliga (comparação). */
const HC_QUADROS=(()=>{try{return localStorage.getItem('hc-quadros');}catch{return null;}})();
function hcMeioQuadro(id,c,stride){if(!FIXAS.has(id)||HC_QUADROS==='todos'||c.count<4)return c;
 const ids=[];for(let f=0;f<c.count-1;f+=2)ids.push(f);ids.push(c.count-1);const n=ids.length,v=new Int16Array(n*stride);
 ids.forEach((f,i)=>v.set(c.values.subarray(f*stride,(f+1)*stride),i*stride));
 const tr=(arr,k)=>{if(!arr)return arr;const o=new Array(n*k);ids.forEach((f,i)=>{for(let j=0;j<k;j++)o[i*k+j]=arr[f*k+j];});return o;};
 return {...c,values:v,count:n,fps:(n-1)/c.duration,heads:tr(c.heads,3),hands:tr(c.hands,3),maoE:tr(c.maoE,3),ferramenta:tr(c.ferramenta,6)};}
"""
    a = "export async function loadNpcModels("
    assert t.count(a) == 1, ('4 meio quadro (função)', t.count(a))
    t = t.replace(a, MEIO + a)
    return h[:m[0].start(2)] + base64.b64encode(t.encode('utf-8')).decode() + h[m[0].end(2):]


def varejo_antigo(h):
    """[1.4.1] #5 o e-mail "Varejo: conferir antes de decidir" (Renata, da 1ª versão do computador) aparecia no 1º dia sem ninguém
    apresentar. O projeto da Renata que vale é o da campanha ("Pedido da Renata: como nossos clientes compram", pessoalmente, 4 etapas),
    que continua. Sai da tela o antigo: o e-mail, o cartão em Tarefas e o arquivo varejo_amostra.csv. O código e o save ficam
    (quem já entregou o antigo continua com ele contado; missionDone aceita os dois). Aprovado pelo David em 11/12."""
    h = trocar(h, "if(retailAvailable())people.push(", "if(false&&retailAvailable())people.push(", '5 e-mail do varejo antigo')
    h = trocar(h, "function tasks(){return introTasks()+retailCard();}", "function tasks(){return introTasks();}", '5 cartão do varejo antigo')
    h = trocar(h, "files.push({id:'retail-data',", "if(false)files.push({id:'retail-data',", '5 arquivo do varejo antigo')
    # o início antigo do computador (se aparecer) não oferece mais as duas demandas da 1ª versão
    h = trocar(h, '<section class="panel guided-requests"><h2>Tarefas disponíveis</h2><div><button class="secondary" data-task="intro">',
               '<section class="panel guided-requests" hidden><h2>Tarefas disponíveis</h2><div><button class="secondary" data-task="intro">', '5 início antigo')
    # 5b · e-mail da Helena sem o botão "Abrir primeira demanda" (abria a demanda antiga "Conheça a base", que ia para a agenda
    #      e nada concluía; pedido do David em 11/12). O texto do e-mail fica.
    h = trocar(h, "${p.action}${icon('arrow')}</button></article>",
               "${p.action}${icon('arrow')}</button>`}</article>", '5b botão da Helena (fim)')
    h = trocar(h, '<button class="primary" ${p.retailResponse?',
               '${inboxSelected===0&&!p.retail&&!p.retailResponse?\'\':`<button class="primary" ${p.retailResponse?', '5b botão da Helena (início)')
    # a demanda antiga não entra mais na agenda; quem já tinha aberto deixa de vê-la (o save não muda de formato)
    h = trocar(h, "function acceptIntro(){const list=tasks();",
               "function acceptIntro(){return null;/* [1.4.1] demanda antiga da Helena saiu */const list=tasks();", '5b acceptIntro')
    h = trocar(h, "&&['active','done'].includes(t.status)).slice(0,100)",
               "&&['active','done'].includes(t.status)&&!(t.id==='intro'&&t.status==='active')).slice(0,100)", '5b agenda sem a demanda antiga')
    return h


def botao_tarefas(h):
    """[1.4.1] o botão Tarefas da barra abria a "Agenda" da 1ª versão, que só recebia a demanda antiga da Helena e o varejo
    antigo (os dois saíram). As 51 tarefas nunca passavam por ela, então ficava sempre vazia, mesmo com o botão aceso.
    Agora ele mostra o mesmo "O que fazer agora" do computador e o nível, com um botão para ir ao computador.
    Escolha do David em 11/12 (opção A). O save não muda."""
    h = trocar(h, "root.hcCampaign.painel=painelComputador;root.hcCampaign.painelAcao=painelAcao;",
               "root.hcCampaign.painel=painelComputador;root.hcCampaign.painelAcao=painelAcao;root.hcCampaign.irComputador=hcIrAoComputador;root.hcCampaign.conversando=()=>!!dialogue;   /* [1.4.1] botão Tarefas da barra */",
               'tarefas: ir ao computador')
    h = trocar(h, "function agendaBody(){", HC_AGENDA_JS + "function agendaBody(){if(hcAgendaCampanha())return;", 'tarefas: lista da campanha')
    h = trocar(h, '<small>PRAZOS DO JOGO</small><h2 id="hc-agenda-title">Agenda</h2>',
               '<small>SEU TRABALHO</small><h2 id="hc-agenda-title">Tarefas</h2>', 'tarefas: título')
    h = trocar(h, "taskButton.title='Agenda e prazos';", "taskButton.title='Tarefas';", 'tarefas: dica do botão')
    h = trocar(h, "taskButton.setAttribute('aria-label','Agenda: '+list.length+' tarefa(s)'+(urgent==='red'?', prazo vencido':urgent==='yellow'?', prazo próximo':''));",
               "taskButton.setAttribute('aria-label','Tarefas');", 'tarefas: nome do botão')
    return h


HC_AGENDA_JS = r"""function hcAgendaCampanha(){/* [1.4.1] o botão Tarefas mostra as tarefas de verdade (a agenda antiga só recebia as demandas da 1ª versão) */
 const c=root.hcCampaign;if(!c?.painel)return false;let p;try{p=c.painel();}catch{return false;}
 const box=agenda.querySelector('#hc-agenda-list'),fala=!!c.conversando?.(),a=p.agora||{},n=p.nivel||{};
 const chave=JSON.stringify([a.tipo,a.titulo,a.rotulo,a.texto,n.cargo,n.feitas,n.total,fala]);if(box.dataset.hcChave===chave)return true;   /* só redesenha quando muda (o clique não se perde) */
 box.dataset.hcChave=chave;box.replaceChildren();
 const el=(tag,css,txt)=>{const e=document.createElement(tag);if(css)e.style.cssText=css;if(txt!=null)e.textContent=txt;return e;};
 const card=el('article','display:flex;flex-direction:column;gap:6px;padding:14px 16px;border-radius:12px;background:#fff8e6;border:1px solid #ecd9a6;color:#2b2416');
 card.append(el('small','font-size:11px;letter-spacing:.08em;color:#8a6d2a;font-weight:700','O QUE FAZER AGORA'),el('strong','font-size:17px',a.titulo||''),el('span','font-size:13px;color:#6b5a3a',a.rotulo||''));
 if(a.texto)card.append(el('p','margin:4px 0 0;font-size:14px;line-height:1.45',a.texto));
 if(['tarefa','nova','integracao'].includes(a.tipo)&&fala)card.append(el('p','margin:6px 0 0;font-size:13px;color:#6b5a3a','Feche esta janela, termine a conversa e depois vá até o computador.'));
 else if(['tarefa','nova','integracao'].includes(a.tipo)){const b=el('button','align-self:flex-start;margin-top:8px;padding:8px 16px;border-radius:8px;border:0;background:#e6ad2a;color:#1d1d1d;font-weight:700;cursor:pointer','💻 Ir para o computador');b.onclick=()=>{agenda.close();c.irComputador?.();};card.append(b);}
 box.append(card);
 if(n.cargo)box.append(el('p','margin:12px 2px 0;font-size:14px',n.cargo+' · '+n.feitas+' de '+n.total+' tarefas deste nível'+(n.proximo?' · depois vem '+n.proximo:'')));
 return true;}
"""


def aplicar(h):
    h = etapa1(h)
    h = etapa2(h)
    h = etapa3(h)
    h = etapa4(h)
    h = varejo_antigo(h)
    h = botao_tarefas(h)
    return h
