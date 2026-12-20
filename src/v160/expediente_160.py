"""Teste da 1.5.0 · item 2 e pedido do David de 18/12/2026.

1. Barra da direita: o botão "⋯" (equipe) vira a caixa do Expediente (📋), do mesmo tamanho da foto da Renata.
   Se algum NPC tem assunto novo, a caixa ganha o "!".
2. "Seu expediente": saem "Ir à estação", "Tomar café" e "Beber água" (o grupo "Pausa" some sozinho).
   Entra o bloco "Quem tem assunto novo", com o rosto de cada NPC que tem novidade.
3. "Equipe": o NPC com assunto novo ganha o "!" no rosto e vem primeiro na lista.
4. Pergunta A/B/C da tarefa: pergunta legível (sem marca-texto) e a opção escolhida bem marcada.

Assunto novo = "Puxar assunto" ainda não visto no registro atual, ou presente (🎁) ainda não aberto.
"""
import hcmod

# --- funções novas: entram antes de refreshRail ---
NOV_A = "function refreshRail(){\n if(!rail)return;"
NOV_B = ("/* [teste 1.5.0 #2] quem tem assunto novo para conversar */\n"
    "function hcNovidade(id){try{if(typeof hcAusente==='function'&&hcAusente(id))return false;const nv=nivelVinculo(state,id);if(nv.idx===0)return false;"
    "const reg=registro(state,id,rank()),p=content.papos?.[id]?.[reg];if(p&&liberado(p)&&nv.idx>=2&&!state.asked[id+':papo:'+reg])return true;"
    "const ch=nextScene()?.capitulo||6,vistos=(state.frutos||{})[id]||[];return hcFrutosDisponiveis(id,nv,ch).some(f=>!vistos.includes(f.i));}catch(e){return false;}}\n"
    "function hcQuemTemNovidade(){if(state.onboarding!=='ready')return [];return Object.keys(NPC_KEYS).filter(hcNovidade);}\n"
    + NOV_A)

# --- barra da direita: ⋯ vira a caixa do Expediente ---
RAIL_A = "const team=button('⋯',()=>showTeam());team.title='Conversar com a equipe';rail.append(team);"
RAIL_B = ("{const n=hcQuemTemNovidade().length,b=button('',()=>openJournal());b.classList.add('hc-rail-expediente');"   # [teste 1.5.0 #2]
    "b.append(el('span','📋','hc-rail-ic'));if(n)b.append(el('span','!','hc-campaign-badge'));"
    "b.title=n?'Expediente · '+n+(n>1?' colegas com assunto novo':' colega com assunto novo'):'Expediente';rail.append(b);}")

# --- Seu expediente: tira estação, café e água; entra "Quem tem assunto novo" ---
JOR_A = (" d.append(button('Conversar com a equipe',()=>{d.close();showTeam();}),button('Ir à estação',()=>{d.close();root.hcOffice.desk();}),button('Configurações',()=>{d.close();settings();}));\n"
         " d.append(button('Tomar café',()=>{d.close();environment('coffee');}),button('Beber água',()=>{d.close();environment('water');}));")
JOR_B = (" if(state.onboarding==='ready'){const quem=hcQuemTemNovidade(),box=el('div',undefined,'hcj-novidades');box.append(el('h3',quem.length?'Quem tem assunto novo':'Conversas em dia'));"   # [teste 1.5.0 #2]
         "if(quem.length){const g=el('div',undefined,'hcj-novidades-rostos');for(const id of quem){const b=button('',()=>{d.close();travelTo(id,()=>questions(id));});b.append(face(id),el('span','!','hc-campaign-badge'),el('small',actorName(id).split(' ')[0]));b.title='Conversar com '+actorName(id);g.append(b);}box.append(g);}"
         "else box.append(el('p','Ninguém com assunto novo agora. Quando alguém tiver novidade, o ! aparece aqui e na caixa do Expediente.'));d.append(box);}\n"
         " d.append(button('Conversar com a equipe',()=>{d.close();showTeam();}),button('Configurações',()=>{d.close();settings();}));")

# --- Equipe: ! no rosto e quem tem novidade vem primeiro ---
EQ_A = "for(const id of Object.keys(NPC_KEYS)){const b=button(actorName(id),()=>{d.close();travelTo(id,()=>questions(id));});b.prepend(face(id));grid.append(b);}"
EQ_B = ("const nov=hcQuemTemNovidade();for(const id of [...nov,...Object.keys(NPC_KEYS).filter(x=>!nov.includes(x))]){const b=button(actorName(id),()=>{d.close();travelTo(id,()=>questions(id));});b.prepend(face(id));"   # [teste 1.5.0 #2]
        "if(nov.includes(id)){b.classList.add('hc-tem-novidade');b.append(el('span','!','hc-campaign-badge'));b.title='Tem assunto novo';}grid.append(b);}")

# --- CSS (no fim do CSS da campanha, camada_06) ---
CSS_ANCORA = ".hc-ex-interp button.escolhida{border:2px solid #d9822b;background:#fff1dc}"
CSS_JOGO_ANCORA = ".hc-campaign-rail .hc-campaign-face{width:100%;height:100%;object-fit:cover;object-position:center 17%;border-radius:12px}"
CSS_JOGO = r"""
/* [teste 1.5.0 #2] caixa do Expediente na barra da direita */
.hc-campaign-rail button.hc-rail-expediente{display:grid;place-items:center;background:#fff9e9}
.hc-campaign-rail .hc-rail-ic{font-size:27px;line-height:1}
/* [teste 1.5.0 #2] Seu expediente: quem tem assunto novo */
.hcj-novidades{background:#fff6e0;border:1px solid #ecd59a;border-radius:14px;padding:12px 14px;display:grid;gap:10px}
.hcj-novidades h3{margin:0;font-size:15px;color:#5a3d0a}
.hcj-novidades p{margin:0;font-size:14px;color:#6b5a3a}
.hcj-novidades-rostos{display:flex;flex-wrap:wrap;gap:12px}
.hcj-novidades-rostos button{position:relative;display:grid;justify-items:center;gap:4px;width:76px;padding:6px 4px!important;border:2px solid #e3c98a!important;border-radius:14px!important;background:#fff!important;cursor:pointer;box-shadow:0 3px #d8bf7f!important}
.hcj-novidades-rostos button:hover{transform:translateY(-2px);border-color:#d9822b!important}
.hcj-novidades-rostos .hc-campaign-face{width:52px;height:52px;object-fit:cover;object-position:center 17%;border-radius:10px}
.hcj-novidades-rostos small{font-size:12.5px;font-weight:700;color:#3b3320}
/* [teste 1.5.0 #2] Equipe: quem tem assunto novo */
.hc-campaign-team-grid button{position:relative}
.hc-campaign-team-grid button.hc-tem-novidade{border:2px solid #d9822b!important;background:#fff6e0!important}
"""
CSS = r"""
/* [teste 1.5.0 · pergunta A/B/C] pergunta legível e escolha bem marcada */
html body.workstation .hc-ex-interp{background:#fffaf0!important;border:1px solid #ead9b0!important;border-radius:12px!important;padding:14px 16px!important;gap:10px!important}
html body.workstation .hc-ex-interp strong{font-size:13px!important;letter-spacing:.06em;text-transform:uppercase;color:#9a6a1c!important}
html body.workstation .hc-ex-interp p{background:none!important;color:#1f2a36!important;font-size:16px!important;font-weight:600!important;line-height:1.5!important;margin:0 0 2px!important}
html body.workstation main.main .hc-campaign-workspace .hc-ex-interp button{display:flex!important;align-items:flex-start;gap:10px;text-align:left;background:#fff!important;background-image:none!important;color:#26323d!important;border:1.5px solid #d9d2c0!important;border-radius:10px!important;box-shadow:0 2px 0 #ebe4d2!important;padding:10px 12px!important;font-size:14.5px!important;font-weight:500!important;line-height:1.45!important;cursor:pointer;transition:border-color .15s,background .15s,transform .1s}
html body.workstation main.main .hc-campaign-workspace .hc-ex-interp button:hover{border-color:#d9822b!important;background:#fffaf0!important}
html body.workstation main.main .hc-campaign-workspace .hc-ex-interp button b{flex:0 0 26px;height:26px;display:grid;place-items:center;border-radius:50%;background:#f3ead6;color:#9a6a1c!important;font-weight:800}
html body.workstation main.main .hc-campaign-workspace .hc-ex-interp:has(button.escolhida) button:not(.escolhida){opacity:.6}
html body.workstation main.main .hc-campaign-workspace .hc-ex-interp button.escolhida{opacity:1;border:2px solid #2e7d5b!important;background:#eaf6ef!important;box-shadow:0 0 0 3px #cfe9db!important;font-weight:600!important;color:#173b2b!important}
html body.workstation main.main .hc-campaign-workspace .hc-ex-interp button.escolhida b{background:#2e7d5b;color:#fff!important}
html body.workstation .hcv-saida .hc-ex-interp,html body.workstation .hcv-pane .hc-ex-interp{background:#fffaf0!important;border-color:#ead9b0!important}
"""


def aplicar(h):
    h = hcmod.trocar(h, NOV_A, NOV_B, 'teste 1.5.0 #2 quem tem assunto novo')
    h = hcmod.trocar(h, RAIL_A, RAIL_B, 'teste 1.5.0 #2 caixa do Expediente na barra')
    h = hcmod.trocar(h, JOR_A, JOR_B, 'teste 1.5.0 #2 Seu expediente sem pausas')
    h = hcmod.trocar(h, EQ_A, EQ_B, 'teste 1.5.0 #2 Equipe com !')
    h = hcmod.trocar(h, CSS_JOGO_ANCORA, CSS_JOGO_ANCORA + CSS_JOGO, 'teste 1.5.0 #2 CSS do Expediente')
    h = hcmod.trocar(h, CSS_ANCORA, CSS_ANCORA + CSS, 'teste 1.5.0 CSS da pergunta A/B/C')
    return h
