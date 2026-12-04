"""1.4.0 · créditos do rato (Field Mouse, de Mewn, CC-BY 4.0: o nome do autor precisa aparecer no jogo).
uso como módulo: h = creditos_140.aplicar(h)
Entra em dois lugares:
 1. créditos finais que sobem na tela (lista CREDITOS, seção "Cenário 3D"), em ordem alfabética;
 2. editor do jogo → "Ajuda e créditos" → "Autores e licenças".
A lista CREDITOS é um módulo base64 dentro de outro módulo base64, por isso decodifica e codifica nos dois níveis."""
import re, base64

LINHA = '"Mewn · Field Mouse (CC-BY 4.0, adaptado)", '
AJUDA = ('Field Mouse (o rato da copa): Mewn — https://sketchfab.com/meewn — CC-BY 4.0: '
         'https://creativecommons.org/licenses/by/4.0/ — alterações: malha reduzida e animação simplificada para o jogo.<br>')


def aplicar(h):
    assert 'Field Mouse (o rato' not in h, 'essa build já tem o crédito do rato'
    # 1. créditos finais
    achou = 0
    for m in re.finditer(r'data:text/javascript;base64,([A-Za-z0-9+/=]{1000,})', h):
        try:
            js = base64.b64decode(m.group(1)).decode('utf-8')
        except Exception:
            continue
        k = re.search(r'import \{CREDITOS\} from "data:text/javascript;base64,([A-Za-z0-9+/=]+)"', js)
        if not k:
            continue
        c = base64.b64decode(k.group(1)).decode('utf-8')
        assert c.count('"noirgen ·') == 1, 'não achei o lugar do crédito na seção Cenário 3D'
        c = c.replace('"noirgen ·', LINHA + '"noirgen ·')
        js = js[:k.start(1)] + base64.b64encode(c.encode('utf-8')).decode() + js[k.end(1):]
        h = h[:m.start(1)] + base64.b64encode(js.encode('utf-8')).decode() + h[m.end(1):]
        achou += 1
        break
    assert achou == 1, 'módulo dos créditos finais não encontrado'
    # 2. Ajuda e créditos do editor
    a = 'VNB: Leo — preservar os termos e créditos do pacote original.<br></details>'
    assert h.count(a) == 1, 'não achei "Autores e licenças"'
    h = h.replace(a, a.replace('</details>', AJUDA + '</details>'))
    b = 'xícara e ações de trabalho: Hook &amp; Commit</section>'
    assert h.count(b) == 1
    h = h.replace(b, 'rato: Mewn (CC-BY 4.0) · ' + b)
    return h
