"""Pedido do David, 18/12/2026 ("MUITO IMPORTANTE: melhore a sincronização da história").
Proposta aprovada: 01_documentacao/proposta_sincronizacao_historia.md.

Antes: o HookZap sorteava as mensagens das 15 histórias soltas (no máximo 3 por dia, uma por história por
dia), então uma história levava ~10 dias de jogo e aparecia longe das cenas que falavam dela.
Agora:
1. Cada história tem uma JANELA: começa depois de uma cena e termina antes de outra (HC_JANELA).
   Fora da janela, ela não começa.
2. Dentro da janela, a mensagem seguinte da mesma história pode vir no mesmo dia (30 min depois da resposta).
   Limite do dia 3 → 8, intervalo entre mensagens 100 → 40 min (+ até 40 de sorteio).
3. A cena do fim da janela ESPERA a história terminar. Enquanto espera, a história anda depressa
   (12 min depois de cada resposta, como a chuva) e o painel da direita mostra o Caio avisando do HookZap.
   Se a história não puder andar (contato hostil, cronologia), a cena não espera: nada trava.
4. "A planilha que vazou" (sigilo) e "A sala que ainda não existe" (expansao) passam do sênior para o pleno,
   porque as cenas que falam delas (H13 a N06 e H19 a H24) são do pleno.
"""
import hcmod

JANELA_JS = ("{agua:['H04','N02'],rede:['H05','H09'],chuva:['H07','H08'],cafe:['H08','H11'],xerox:['H09','H12'],"
             "fornecedores:['H13','H15'],energia:['H14','H16'],sigilo:['H13','N06'],visitas:['H16','N04'],"
             "expansao:['H19','H24'],equipe:['H20','H23'],evento:['H21','H24'],cliente:['H25','H28'],"
             "memoria:['H26','H29'],fechamento:['H33','H35']}")
FIM_JS = ("{N02:['agua'],H09:['rede'],H08:['chuva'],H11:['cafe'],H12:['xerox'],H15:['fornecedores'],H16:['energia'],"
          "N06:['sigilo'],N04:['visitas'],H24:['expansao','evento'],H23:['equipe'],H28:['cliente'],H29:['memoria'],H35:['fechamento']}")

# ---------- estação (motor do HookZap) ----------
E1_A = "  const arcById = new Map(catalog.arcs.map(a => [a.id, a]));\n"
E1_B = E1_A + (
    "  /* [18/12 David] sincronização: cada história do HookZap tem janela entre cenas */\n"
    "  const HC_JANELA=" + JANELA_JS + ";\n"
    "  for(const e of events)if(e.arc==='sigilo'||e.arc==='expansao')e.minRank=Math.min(e.minRank,1);\n"
    "  catalog.rules.dailyLimit=Math.max(catalog.rules.dailyLimit,8);catalog.rules.minGapMinutes=Math.min(catalog.rules.minGapMinutes,40);\n"
    "  function hcCenasVistas(){try{return JSON.parse(window.parent.localStorage.getItem('hc-computer-campaign-v1')||'{}').scenes||{};}catch{return {};}}\n"
    "  function hcNaJanela(e){const j=HC_JANELA[e.arc];return !j||!!hcCenasVistas()[j[0]];}\n"
    "  function hcPressa(){try{const p=window.parent.hcZapPressa;return Array.isArray(p)?p:[];}catch{return [];}}\n"
    "  function hcArcoPendente(a){return events.some(e=>e.arc===a&&state.records[e.id]&&state.records[e.id].status!=='closed')||eligible().some(e=>e.arc===a);}\n")

E2_A = "function eligible(){return events.filter(e=>!state.records[e.id]&&"
E2_B = "function eligible(){return events.filter(e=>!state.records[e.id]&&hcNaJanela(e)&&"

E3_A = ("    const hcSoChuva=!(at>=state.nextAt&&count<catalog.rules.dailyLimit)&&eligible().some(e=>e.arc==='chuva'&&e.prerequisite&&day(state.records[e.prerequisite].closedAt)===day(at)&&at-state.records[e.prerequisite].closedAt>=12);   /* [1.4.2] a chuva acontece num dia so */\n"
        "    if(at%1440>=490&&at%1440<=1040&&(hcSoChuva||at>=state.nextAt&&count<catalog.rules.dailyLimit)&&pending<catalog.rules.maxPending){\n"
        "      const busyContacts=new Set(events.filter(e=>state.records[e.id]&&state.records[e.id].status!=='closed').map(e=>e.contact));\n"
        "      const candidates=eligible().filter(e=>!busyContacts.has(e.contact)&&(!e.prerequisite||e.arc==='chuva'||day(state.records[e.prerequisite].closedAt)<day(at))).filter(e=>!hcSoChuva||e.arc==='chuva');\n"
        "      if(candidates.length){\n"
        "        // Resume a running story before introducing too many unrelated threads.\n"
        "        const progressing=candidates.filter(e=>e.chapter>1);\n"
        "        const hcChuvaSeg=candidates.filter(e=>e.arc==='chuva'&&e.prerequisite);const pool=hcChuvaSeg.length?hcChuvaSeg:progressing.length&&random()<.65?progressing:candidates;\n")
E3_B = ("    /* [18/12 David] janela por cena: dentro dela a história anda no mesmo dia; com a cena esperando, anda depressa */\n"
        "    const hcPr=hcPressa();\n"
        "    const hcLiberado=e=>{if(!e.prerequisite)return true;const c=state.records[e.prerequisite]?.closedAt??-1e9;if(e.arc==='chuva'||hcPr.includes(e.arc))return at-c>=12;if(HC_JANELA[e.arc])return at-c>=30;return day(c)<day(at);};\n"
        "    const busyContacts=new Set(events.filter(e=>state.records[e.id]&&state.records[e.id].status!=='closed').map(e=>e.contact));\n"
        "    const hcTodos=eligible().filter(e=>!busyContacts.has(e.contact)&&hcLiberado(e));\n"
        "    const hcUrgentes=hcTodos.filter(e=>(e.arc==='chuva'&&!!e.prerequisite)||hcPr.includes(e.arc));\n"
        "    if(at%1440>=490&&at%1440<=1040&&(hcUrgentes.length||at>=state.nextAt&&count<catalog.rules.dailyLimit)&&pending<catalog.rules.maxPending){\n"
        "      const candidates=hcUrgentes.length?hcUrgentes:hcTodos;\n"
        "      if(candidates.length){\n"
        "        // Resume a running story before introducing too many unrelated threads.\n"
        "        const progressing=candidates.filter(e=>e.chapter>1);\n"
        "        const pool=hcUrgentes.length?hcUrgentes:progressing.length&&random()<.65?progressing:candidates;\n")

E4_A = "  return {tick,reply,markRead,unread,threads,pendingFor,contextFor,flush,eligible,rank,aviso,"
E4_B = "  return {arcoPendente:hcArcoPendente,tick,reply,markRead,unread,threads,pendingFor,contextFor,flush,eligible,rank,aviso,"

E5_A = "window.hcZapLido=c=>{"
E5_B = "window.hcZapArcoPendente=a=>{try{return zapEngine.arcoPendente(a);}catch{return false;}};   /* [18/12 David] a cena espera a história do HookZap */\n" + E5_A

# ---------- campanha ----------
C1_A = "function availableScene(){return story.find(c=>readyScene(state,c,rank())&&!esperaTarefas(c));}"
C1_B = ("/* [18/12 David] a cena do fim da janela espera a história do HookZap (só se o computador já existe e a história pode andar) */\n"
        "const HC_ZAP_FIM=" + FIM_JS + ";\n"
        "function hcZapDevendo(c){const arcs=c&&HC_ZAP_FIM[c.id];if(!arcs)return [];const w=workspaceDoc?.defaultView;if(!w?.hcZapArcoPendente)return [];return arcs.filter(a=>w.hcZapArcoPendente(a));}\n"
        "function hcCenaEsperandoZap(){const c=story.find(c=>readyScene(state,c,rank())&&!esperaTarefas(c));return c&&hcZapDevendo(c).length?c:null;}\n"
        "function availableScene(){const c=story.find(c=>readyScene(state,c,rank())&&!esperaTarefas(c));const dev=hcZapDevendo(c);globalThis.hcZapPressa=dev;return dev.length?undefined:c;}")

C2_A = " {const w=!availableScene()&&cenaEsperando();if(w){"
C2_B = (" {const z=!availableScene()&&hcCenaEsperandoZap();if(z){const b=button('',()=>speak([{personagem:'caio',expressao:'sorrindo',texto:'Ei, {jogador}, o HookZap tá pegando fogo 🔥 Dá uma olhada lá antes de seguir: essa conversa faz parte do que vem agora.'}],{title:'Antes de seguir',choices:[{id:'pc',texto:'💻 Ir para o computador'}],onchoice:()=>{closeDialogue();hcIrAoComputador();}}));b.append(face('caio'),el('span','💬','hc-campaign-badge'));b.title='A história continua depois do HookZap';rail.append(b);}}   /* [18/12 David] */\n"
        + C2_A)


def aplicar(h):
    h = hcmod.trocar(h, E1_A, E1_B, 'HookZap janelas: definições')
    h = hcmod.trocar(h, E2_A, E2_B, 'HookZap janelas: elegível só na janela')
    h = hcmod.trocar(h, E3_A, E3_B, 'HookZap janelas: ritmo')
    h = hcmod.trocar(h, E4_A, E4_B, 'HookZap janelas: arcoPendente')
    h = hcmod.trocar(h, E5_A, E5_B, 'HookZap janelas: aviso para a campanha')
    h = hcmod.trocar(h, C1_A, C1_B, 'HookZap janelas: cena espera')
    h = hcmod.trocar(h, C2_A, C2_B, 'HookZap janelas: aviso no painel')
    return h
