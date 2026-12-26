"""1.7.0 · parte 5 · cenário que o David salvou no editor em 26/12/2026 (05h22): pasta dados_editor_20261226.
Usa a troca da 1.4.1 (dados_editor_141) e mantém a altura da Lourdes (Diarista) ajustada depois de 06/12.
A "Xícara Hook Commit" da 1.6.0 ficava na mesa em L do pleno (mesa_de_canto_02). O David tirou essa mesa; a que ficou
já tem xícara, então a outra só volta se a mesa em L voltar (senão ficava no ar)."""
import json, os
import hcmod, dados_editor_141

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados_editor_20261226')
K = 'const HC_LAYOUT_PADRAO='
X = 'catalog-hc160-xicara-pleno'


def _lay(h):
    i = h.index(K) + len(K)
    d, f = json.JSONDecoder().raw_decode(h, i)
    return d, i, f


def aplicar(h):
    velho = _lay(h)[0]
    assert h.count("-x160'") == 1; h = h.replace("-x160'", "'")   # revisão com o sufixo da xícara (1.6.0): a troca da 1.4.1 espera só números
    h = dados_editor_141.aplicar(h, PASTA)
    novo, i, f = _lay(h)
    novo['npcs']['Diarista']['aparencia'] = velho['npcs']['Diarista']['aparencia']
    A, B = velho['andares']['terreo'], novo['andares']['terreo']
    if any(n == 'mesa_de_canto_02' and p not in B['excluidas'] for p, n in B['nomes'].items()):
        for c in ('adicionados', 'pecas'):
            B[c] += [p for p in A[c] if p['id'] == X]
        for c in ('cargos', 'nomes'):
            B[c][X] = A[c][X]
    return h[:i] + json.dumps(novo, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[f:]   # textos já estão no formato bruto (latin-1)
