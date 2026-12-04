"""Objetos embutidos nos personagens (pedido do David, 30/11/2026): vale para o jogo e para o editor.
- Mouse embutido da Helena e do Marcos (e, desde 04/12, também o do Sérgio) (o mouse que se mexia na mesa, desenhado junto com o NPC): não aparece mais.
  No lugar, o David põe um mouse do catálogo pelo editor de cenário, com posição livre.
- Livro verde do Sérgio (da rotina antiga de buscar o livro, desligada desde a 1.1.0): não aparece mais.
Para voltar a mostrar: root.hcMouseEmbutido = true / root.hcLivroEmbutido = true.
uso: from embutidos_motor import patch_motor; h = patch_motor(h)"""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


def patch_motor(h):
    if 'hcMouseEmbutido' in h:
        # build que já tinha a regra de 30/11: só põe o Sérgio na lista
        return h.replace("({Helena:1,Marcos:1})", "({Helena:1,Marcos:1,'Sérgio':1})")
    h = _troca(h, "for(const [buffer,mesh] of [[npc.mouseBuffer,npc.mouseMesh],[npc.buffer,npc.mesh]])",
               "for(const [buffer,mesh] of ((root.hcMouseEmbutido||!({Helena:1,Marcos:1,'Sérgio':1})[npc.name])?[[npc.mouseBuffer,npc.mouseMesh],[npc.buffer,npc.mesh]]:[[npc.buffer,npc.mesh]]))   /* [30/11] mouse embutido só se pedido */",
               'mouse antigo')
    h = _troca(h, "draw('npc-mouse-'+actor.meta.id,npc.mouseMesh);return true;",
               "if(root.hcMouseEmbutido||!({Helena:1,Marcos:1,'Sérgio':1})[npc.name])draw('npc-mouse-'+actor.meta.id,npc.mouseMesh);return true;   /* [30/11] mouse embutido só se pedido */",
               'mouse novo')
    h = _troca(h, "draw('sergioBook',", "if(root.hcLivroEmbutido)draw('sergioBook',", 'livro do Sérgio')
    return h


if __name__ == '__main__':
    import sys
    p = sys.argv[1]
    h = open(p, encoding='utf-8').read()
    h = patch_motor(h)
    open(p, 'w', encoding='utf-8', newline='').write(h)
    print('embutidos: ok em', p)
