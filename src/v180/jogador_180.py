"""1.8.0 · tela "Seu jogador" sem rolagem (David, 01/01/2027, imagem marcada): o cargo sai do canto de cima e fica
embaixo da foto; o cartão azul estreita, e o nome, a origem e os botões sobem e ganham largura.
Só vale para a tela de continuar a partida (jogador já escolhido). O save não muda.
O código dessa tela fica no mapa de módulos da página (game/player-selection.mjs), fora do alcance do hcmod."""
import base64, os

MARCA = '"game/player-selection.mjs":"data:text/javascript;base64,'
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jogador.css'), encoding='utf-8').read().strip()
TROCAS = [
    ("hero.replaceChildren(portrait(selected));", "hero.replaceChildren(portrait(selected),...hero.querySelectorAll('.hc-start-level'));"),
    ("if(locked)details.append(hero);", "if(locked){const cargo=shell.querySelector('.hc-start-level');if(cargo)hero.append(cargo);details.append(hero);"
     "if(!doc.getElementById('hc-jogador-180')){const e=doc.createElement('style');e.id='hc-jogador-180';e.textContent=`" + CSS + "`;doc.head.append(e);}}"),
]


def aplicar(h):
    assert h.count(MARCA) == 1, 'módulo da tela do jogador'
    i = h.index(MARCA) + len(MARCA); j = h.index('"', i)
    t = base64.b64decode(h[i:j]).decode('utf-8')
    for a, b in TROCAS:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    return h[:i] + base64.b64encode(t.encode('utf-8')).decode() + h[j:]
