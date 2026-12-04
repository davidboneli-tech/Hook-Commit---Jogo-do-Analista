"""1.4.0 · NPC para de teclar e vira para o jogador durante a conversa (pedido do David, 04/12/2026).
Antes: na conversa, só quem estava falando fazia o gesto ("fala", "sim", "não") e girava a cadeira; os outros
NPCs da cena (e o próprio NPC enquanto o jogador respondia) voltavam a teclar.
Agora, enquanto a caixa de diálogo está aberta, todo NPC da cena que está perto do jogador (até 4 m):
 - sentado teclando: para de teclar (fica na pose sentada da fala, parada) e gira a cadeira para o jogador;
 - em pé: vira de frente para o jogador.
O jogador fica no ponto de conversa marcado no editor (Equipe → Ponto de conversa), então o NPC vira para esse ponto.
Quando o diálogo fecha, tudo volta ao normal (o giro volta devagar, como já era).
uso como módulo, depois do editor_dados: h = conversa_140.aplicar(h)"""
import base64

GIRO_SENTADO = 0.75   # giro máximo da cadeira (rad, ~43°); antes era 0.55 (~31°) só no gesto
DIST = 4.0            # só quem está perto do jogador escuta
OUVIR_CLIP = 'fala'   # pose sentada de quem escuta: clipe sentado da fala, parado
OUVIR_T = 0.0


def _troca(h, velho, novo):
    assert h.count(velho) == 1, ('âncora', velho[:80], h.count(velho))
    return h.replace(velho, novo, 1)


MOTOR = [
    # conjunto de quem está na conversa
    ("const npcGestos=new Map(),npcGiro=new Map();",
     "const npcGestos=new Map(),npcGiro=new Map(),npcConversa=new Set();   /* [1.4.0] NPCs na conversa aberta */"),
    # API para o diálogo avisar quem está na conversa
    ("gesto:(name,tipo,repete=false,olhar=true)=>",
     "conversa:lista=>{npcConversa.clear();for(const n of lista||[])npcConversa.add(n);},   /* [1.4.0] */\n gesto:(name,tipo,repete=false,olhar=true)=>"),
    # sem gesto, na conversa e teclando → para de teclar (pose do "sim" parada)
    ("let gestoSentado=false;{const g=!editState.on&&npcGestos.get(npc.name);if(g&&(clip==='typing'||clip==='idle')){",
     "let gestoSentado=false,hcOuvindo=false;{const g=!editState.on&&npcGestos.get(npc.name);if(g&&(clip==='typing'||clip==='idle')){"),
    ("// [#95 · VIRA PARA O JOGADOR]",
     ("/* [1.4.0] OUVINDO: na conversa aberta, quem está perto para de teclar e olha para o jogador */\n"
      " if(!editState.on&&npcConversa.has(npc.name)&&(clip==='typing'||clip==='idle'||gestoSentado||String(clip).endsWith('_pe'))&&Math.hypot(pos.x-anchor.x,pos.z-anchor.z)<@DIST){hcOuvindo=true;\n"
      "  if(clip==='typing'&&!gestoSentado){const oc=globalThis.__hcOuvirClip||'@CLIP',ot=globalThis.__hcOuvirT??@T;if(actor.clips[oc]||actor.carregar?.(oc)){clip=oc;time=ot;gestoSentado=true;}}}\n"
      " // [#95 · VIRA PARA O JOGADOR]").replace('@DIST', str(DIST)).replace('@CLIP', OUVIR_CLIP).replace('@T', str(OUVIR_T))),
    ("const g=!editState.on&&npcGestos.get(npc.name),ativo=g&&(clip!=='walk'),giro=",
     "const g=!editState.on&&npcGestos.get(npc.name),ativo=(g&&(clip!=='walk'))||hcOuvindo,giro="),
    ("if(ativo&&g.olhar!==false){let d=Math.atan2(pos.x-anchor.x,pos.z-anchor.z)-(anchor.angle||0);d=Math.atan2(Math.sin(d),Math.cos(d));alvo=gestoSentado||clip==='typing'?Math.max(-.55,Math.min(.55,d)):d;}",
     "if(ativo&&(hcOuvindo||g.olhar!==false)){let d=Math.atan2(pos.x-anchor.x,pos.z-anchor.z)-(anchor.angle||0);d=Math.atan2(Math.sin(d),Math.cos(d));alvo=gestoSentado||clip==='typing'?Math.max(-%s,Math.min(%s,d)):d;}" % (GIRO_SENTADO, GIRO_SENTADO)),
]

# módulo da campanha (diálogo): avisa quem está na conversa
DIALOGO = [
    ("function gestoDaFala(l){const o=root.hcOffice;if(!o?.gesto)return;o.gesto(null);",
     "function gestoDaFala(l){const o=root.hcOffice;if(!o?.gesto)return;o.gesto(null);"
     "try{o.conversa?.([...new Set((dialogue?.lines||[]).map(x=>NPC_KEYS[x.personagem]).filter(Boolean))]);}catch{}"),
    ("function closeDialogue(){root.hcOffice?.gesto?.(null);",
     "function closeDialogue(){root.hcOffice?.gesto?.(null);root.hcOffice?.conversa?.(null);"),
]

MARCA_MOD = 'function gestoDaFala(l){'


def aplicar(h):
    for v, n in MOTOR:
        h = _troca(h, v, n)
    # o diálogo está num módulo em base64 (data:text/javascript)
    pre = 'data:text/javascript;base64,'
    i = 0; feito = False
    while True:
        i = h.find(pre, i)
        if i < 0:
            break
        a = i + len(pre); b = a
        while b < len(h) and (h[b].isalnum() or h[b] in '+/='):
            b += 1
        try:
            js = base64.b64decode(h[a:b]).decode('utf-8')
        except Exception:
            i = b; continue
        if MARCA_MOD in js:
            for v, n in DIALOGO:
                js = _troca(js, v, n)
            h = h[:a] + base64.b64encode(js.encode('utf-8')).decode() + h[b:]
            feito = True
            break
        i = b
    assert feito, 'módulo do diálogo não achado'
    print('conversa: NPC para de teclar e vira para o jogador')
    return h
