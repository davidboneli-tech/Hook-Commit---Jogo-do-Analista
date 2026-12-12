"""Pente fino no código (01_documentacao/pente_fino_codigo_1.4.1.md), aplicado pelo montar_141.py DEPOIS das correções.
uso como módulo: h = pente_fino.aplicar(h)
Etapa 1 (OK do David em 10/12/2026) · nada visível muda
  B1  marcadores de prazo antigos: a camada está escondida pelo CSS ("os avisos foram transferidos para retratos"),
      mas era recalculada a cada quadro (lista de tarefas lida do localStorage, posição dos NPCs, medidas da tela,
      estilos reescritos). Agora ela confere a cada 2 s se está escondida e, se estiver, não faz nada.
  A2  balão do café do Marcos: módulo inteiro tirado (rotina desligada desde a 1.1.0 e balão escondido pelo CSS);
      ele também rodava a cada quadro.
  A3  funções que ninguém chama: fileRow e retailTotalXP (computador), auraNpcs (motor).
      (writeAutomatic, do save, ficou: 0,3 KB num módulo onde o hcmod.trocar não entra.)
Etapa 2 (OK do David em 10/12/2026) · aura mais leve, mesmo resultado na tela
  B2  a aura (contorno e nome sob o mouse) rodava a cada quadro e custava ~3 ms: contorno do corpo de todos os NPCs
      do andar e o nome de cada peça comparado (sem acento) com cada regra. Agora: contorno só do NPC perto do mouse,
      regra de cada peça guardada, e contorno do objeto só se o mouse estiver dentro da caixa dele na tela.
Etapa 3 (OK do David em 10/12/2026) · barra e computador fechado
  B5  botões da barra reconferidos só quando o estado do jogador muda (e a cada 0,5 s), não a cada quadro.
  B7  com o computador fechado, a área de trabalho (1,5 s) e o ícone do BI (1,2 s) não são repintados;
      ao abrir, repintam na hora. O vigia de 1 s fica (entrega mensagens do HookZap).
Etapa 4 (OK do David em 10/12/2026) · rotinas antigas
  A1  sofá e café do Marcos e livro do Sérgio (desligados desde a 1.1.0) tirados. Ficam versões curtas que fazem o
      que o jogo já faz: os dois na mesa, digitando; hcCoffee com a mesma API, vazia (o save não muda).
Etapa 5 (OK do David em 11/12/2026) · CSS
  A4 + A5  regras de CSS sem uso e declarações sobrescritas por outra igual mais abaixo (pente_css.py).
      Telas antigas (A6, A7) ficaram: a Agenda ainda abre pelo sininho e a barra de cargo escondida é
      refeita pelo mesmo código que põe nome e retrato do jogador.
Etapa 6 (OK do David em 11/12/2026) · luzes
  B4  fim do laço do estúdio de luz que reenviava a Xerox e a máquina de lanches (1,7 MB) ~11x por segundo;
      o estúdio não trabalha com o computador aberto. B3 (chão e escada, ~100 KB por quadro) ficou.
Cada troca confere quantas vezes o trecho aparece e para se não bater (hcmod.trocar)."""
import re, base64
from hcmod import trocar, bruto


def etapa1(h):
    # B1 · marcadores de prazo escondidos não são recalculados a cada quadro
    h = trocar(h, "function updateMarkers(){const canvas=root.querySelector('canvas').getBoundingClientRect(),",
               "let marcOculta=false,marcVista=-1e9;   /* [pente fino 1] camada escondida pelo CSS: não recalcula a cada quadro */\n"
               "function updateMarkers(){const agora=performance.now();if(agora-marcVista>2000){marcVista=agora;marcOculta=getComputedStyle(markerLayer).display==='none';}if(marcOculta)return;"
               "const canvas=root.querySelector('canvas').getBoundingClientRect(),",
               'B1 marcadores escondidos')

    # A2 · módulo do balão do café (o único <script type=module> que contém "Rotina de café indisponível")
    rx = re.compile(r'<script type="module" src="data:text/javascript;base64,([A-Za-z0-9+/=]+)"></script>\n?')
    achou = [m for m in rx.finditer(h) if 'Rotina de café indisponível' in base64.b64decode(m.group(1)).decode('utf-8')]
    assert len(achou) == 1, ('A2 balão do café', len(achou))
    m = achou[0]
    h = h[:m.start()] + h[m.end():]

    # A3 · funções sem chamada
    h = trocar(h, "function fileRow(f){return `<tr data-file=\"${f.id}\" tabindex=\"0\" role=\"button\" aria-label=\"Abrir ${f.name}\">"
                  "<td><div class=\"file\"><span class=\"filetype ${f.type.toLowerCase()}\">${f.type}</span><div>${f.name}<small>${f.desc}</small></div></div></td>"
                  "<td class=\"optional\">${f.owner}</td><td class=\"optional\">${f.updated}</td>"
                  "<td><button data-file=\"${f.id}\" aria-label=\"Abrir ${f.name}\">${icon('chevron')}</button></td></tr>`}",
               '', 'A3 fileRow')
    h = trocar(h, "function retailTotalXP(){const history=gameService()?.history?.();return history?history.reduce((n,t)=>n+(Number(t.xp)||0),0):Number(retailState.delivery?.xp)||0;}",
               '', 'A3 retailTotalXP')
    # writeAutomatic (save, 0,3 KB) fica: está num módulo importado com aspas simples, onde o hcmod.trocar não entra
    h = trocar(h, "function auraNpcs(){return root.hcOffice.anchors?root.hcOffice.anchors():[];}", '', 'A3 auraNpcs')
    return h


def etapa2(h):
    # B2 · aura (contorno amarelo e nome sob o mouse): mesma escolha e mesmo desenho, com menos conta a cada quadro
    # 1. contorno do corpo do NPC só para quem está perto do mouse (longe dele o mouse não pode estar dentro do corpo)
    h = trocar(h, "let hc=null;const cs=n.coords;if(cs&&cs.length>90){",
               "let hc=null;const cs=n.coords;if(cs&&cs.length>90&&Math.abs(dx)<5&&Math.abs(dy)<2.5){   /* [pente fino 2] só perto do mouse */",
               'B2 contorno do NPC perto do mouse')
    # 2. qual regra de nome cada peça segue: calcula uma vez e guarda (antes: tirava acentos de cada nome em cada regra, a cada quadro)
    h = trocar(h, "function auraAlvo(m){",
               "const AURA_REGRA=new WeakMap();   /* [pente fino 2] peça -> regra da aura, refeita se o nome, o item ou a lista mudar */\n"
               "function auraRegra(p){const k=(p.name||'')+'|'+(p.catalogId||'')+'|'+AURA_OBJETOS.length,g=AURA_REGRA.get(p);if(g&&g.k===k)return g.r;"
               "const r=AURA_OBJETOS.find(([re])=>hceNomeBate(re,p))||null;AURA_REGRA.set(p,{k,r});return r;}\n"
               "function auraNaCaixa(P,m){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const q of P){if(q.x<x0)x0=q.x;if(q.x>x1)x1=q.x;if(q.y<y0)y0=q.y;if(q.y>y1)y1=q.y;}return m.x>=x0&&m.x<=x1&&m.y>=y0&&m.y<=y1;}\n"
               "function auraAlvo(m){",
               'B2 regra guardada')
    h = trocar(h, "const r=p.auraNome?[0,p.auraNome]:AURA_OBJETOS.find(([re])=>hceNomeBate(re,p));",
               "const r=p.auraNome?[0,p.auraNome]:auraRegra(p);",
               'B2 usa a regra guardada')
    # 3. contorno do objeto só se o mouse estiver dentro da caixa dele na tela
    h = trocar(h, "for(const c of cand){const h=auraCasco(auraPontos(c));if(!h.length||!auraDentro(h,m.x,m.y))continue;",
               "for(const c of cand){const P=auraPontos(c);if(!auraNaCaixa(P,m))continue;const h=auraCasco(P);if(!h.length||!auraDentro(h,m.x,m.y))continue;",
               'B2 caixa antes do contorno')
    return h


ABERTO = ("let ab=true;try{ab=!!window.parent.document.getElementById('hc-integrated')?.hcComputerOpen;}catch{}")


def etapa3(h):
    # B5 · barra: botões (mesa, xícara, levantar, computador) só são reconferidos quando o estado do jogador muda
    #      (e a cada 0,5 s, por segurança); antes eram buscados e regravados 60 vezes por segundo
    h = trocar(h, "function labels(){let label=",
               "let labelsChave='',labelsHora=0;   /* [pente fino 3] */\nfunction labels(){let label=", 'B5 chave da barra')
    h = trocar(h, "if(status.textContent!==label)status.textContent=label;\n root.querySelector('#hc-desk').disabled=",
               "if(status.textContent!==label)status.textContent=label;\n"
               " {const k=currentFloor+'|'+state+'|'+(cupTime>=0)+'|'+mode+'|'+editState.on,t=performance.now();if(k===labelsChave&&t-labelsHora<500)return;labelsChave=k;labelsHora=t;}   /* [pente fino 3] botões só quando o estado muda */\n"
               " root.querySelector('#hc-desk').disabled=",
               'B5 barra só quando muda')
    # B7 · computador fechado: a área de trabalho e o ícone do BI não são repintados; ao abrir, repintam na hora
    #      (o vigia de 1 s fica: ele também entrega as mensagens do HookZap)
    h = trocar(h, "recortaSimbolo();pintar(true);setInterval(()=>pintar(false),1500);",
               "recortaSimbolo();pintar(true);{let ult=0,antes=false;setInterval(()=>{" + ABERTO +
               "const t=performance.now();if(ab&&(!antes||t-ult>=1500)){ult=t;pintar(false);}antes=ab;},250);}   /* [pente fino 3] fechado não repinta */",
               'B7 área de trabalho')
    h = trocar(h, "setInterval(icone,1200);icone();",
               "{let ult=0,antes=false;setInterval(()=>{" + ABERTO +
               "const t=performance.now();if(ab&&(!antes||t-ult>=1200)){ult=t;icone();}antes=ab;},250);}icone();   /* [pente fino 3] fechado não confere */",
               'B7 ícone do BI')
    return h


REMOVIDOS = []   # trechos tirados pela etapa 4 (para conferir que ninguém mais usa o que estava neles)


def trocar_bloco(h, inicio, fim, novo, nome, fim_incluso=True):
    """troca tudo de `inicio` até `fim` (no motor, script comum da página) por `novo`; cada marca aparece uma vez só"""
    a, f, n = bruto(inicio), bruto(fim), bruto(novo)
    assert h.count(a) == 1, (nome, 'início', h.count(a))
    i = h.index(a)
    j = h.find(f, i)
    assert j > i, (nome, 'fim não achado')
    assert h.count(f) == 1 or not fim_incluso, (nome, 'fim', h.count(f))
    j = j + len(f) if fim_incluso else j
    REMOVIDOS.append(h[i:j])
    return h[:i] + n + h[j:]


def etapa4(h):
    # A1 · rotinas de teste do Marcos (sofá e café) e do Sérgio (livro), desligadas desde a 1.1.0. Nada disso rodava:
    #      os dois ficam sempre "trabalhando". Ficam versões curtas que fazem exatamente o que o jogo faz hoje.
    h = trocar_bloco(h, "function mEnter(next){marcos.state=next;", "\n// Controlled book routine.",
                     "/* [pente fino 4] rotina do sofá do Marcos (desligada desde a 1.1.0) tirada: ele fica na mesa, digitando */\n"
                     "function marcosBody(){return null;}\n"
                     "function computeMarcos(npc){computeSergioWork(npc,marcos.workClock+npc.phase);npc.activity='Trabalhando';return true;}",
                     'A1 sofá do Marcos', fim_incluso=False)
    h = trocar_bloco(h, "function sEnter(next){sergio.state=next;", "\nfunction bookPosition(){",
                     "/* [pente fino 4] rotina do livro do Sérgio (desligada desde a 1.1.0) tirada: ele fica na mesa, digitando; o livro segue desenhado */\n"
                     "function sergioBody(){return null;}\n"
                     "function computeSergioRoutine(npc){npc.mix=0;computeSergioWork(npc,sergio.workClock+npc.phase);}",
                     'A1 livro do Sérgio', fim_incluso=False)
    h = trocar_bloco(h, "// BEGIN_MARCOS_COFFEE", "// END_MARCOS_COFFEE",
                     "/* [pente fino 4] rotina do café do Marcos (desligada desde a 1.1.0) tirada; fica a mesma API, vazia */\n"
                     "root.hcCoffee={enabled:false,visualPivot:()=>null,renderCup:()=>{},start:()=>false,reset:()=>{},"
                     "get:()=>({state:marcos.state,clock:0,cycle:0,bubble:null,activity:npcs[1].activity||'',message:'',position:{...marcos.pos},target:null})};",
                     'A1 café do Marcos')
    h = trocar(h, "startBreak:()=>{if(root.hcCoffee)root.hcCoffee.start();else if(marcos.state==='work')mEnter('prepare');}",
               "startBreak:()=>{root.hcCoffee.start();}", 'A1 startBreak')
    return h


def etapa5(h):
    # A4 + A5 · CSS sem uso e declarações sobrescritas, nas duas páginas (regras em pente_css.py)
    import hcmod, pente_css
    h, contas = pente_css.limpar(h, bruto=hcmod.BRUTO)
    print('pente fino 5 · CSS', contas)
    return h


def etapa6(h):
    # B4 · estúdio de luz (id="hc-luz140"). Laço achado na medição de 11/12/2026: pintar() sobe p.gpuVersion; a assinatura
    #      da parte acesa (parte()) incluía p.gpuVersion; no tique seguinte a parte "mudava", era recalculada (busca por
    #      vizinhos na malha), repintada e a versão subia de novo. A cada 90 ms, para sempre: a impressora Xerox (882 KB)
    #      e a máquina de lanches (846 KB) eram reenviadas à placa de vídeo ~11 vezes por segundo, mesmo com luz fixa.
    #      Agora a assinatura desconta as versões que a própria luz criou (contadas num WeakMap, fora da peça: não vai
    #      para o save do cenário). Mudança feita no editor (applyPiece) continua recalculando a parte, como antes.
    h = trocar(h, "const sig=[k,a.p.gpuVersion,m.length,modo,pt.t0,pt.tol??15].join('|');",
               "const sig=[k,(a.p.gpuVersion||0)-(LUZ_VERSOES.get(a.p)||0),m.length,modo,pt.t0,pt.tol??15].join('|');   /* [pente fino 6] sem as versões da própria luz */",
               'B4 assinatura da parte')
    h = trocar(h, "if(a.p.cloneMesh)a.p.gpuVersion=(a.p.gpuVersion||0)+1;else E.refreshGL?.(a.andar);",
               "if(a.p.cloneMesh){a.p.gpuVersion=(a.p.gpuVersion||0)+1;LUZ_VERSOES.set(a.p,(LUZ_VERSOES.get(a.p)||0)+1);}else E.refreshGL?.(a.andar);",
               'B4 conta as versões da luz')
    # e não trabalha com o computador aberto (o escritório fica coberto; volta em até 90 ms ao fechar)
    h = trocar(h, "function tique(){try{const E=ed();if(!E?.floors)return;",
               "const LUZ_VERSOES=new WeakMap();   /* [pente fino 6] peça -> quantas versões a luz criou */\n"
               " function tique(){try{if(root()?.hcComputerOpen)return;const E=ed();if(!E?.floors)return;",
               'B4 pausa com o computador aberto')
    return h


def aplicar(h):
    h = etapa1(h)
    h = etapa2(h)
    h = etapa3(h)
    h = etapa4(h)
    h = etapa5(h)
    h = etapa6(h)
    return h
