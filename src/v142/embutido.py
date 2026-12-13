"""1.4.2 · troca um trecho dentro de um módulo de __hcEmbeddedModules (JSON "caminho.mjs":"data:text/javascript;base64,...").
O hcmod.trocar não entra nessas camadas (ver correcoes_141.etapa4). Aqui o módulo que contém o trecho é aberto,
trocado (conferindo quantas vezes o trecho aparece) e recodificado no mesmo lugar."""
import re, base64

_MOD = re.compile(r'"([^"]+\.mjs)":"(data:text/javascript;base64,)([A-Za-z0-9+/=]+)"')


def trocar(h, a, b, nome, n=1):
    achados = []
    for m in _MOD.finditer(h):
        t = base64.b64decode(m.group(3)).decode('utf-8')
        if a in t:
            achados.append((m, t))
    assert len(achados) == 1, (nome, 'módulos com o trecho:', [x[0].group(1) for x in achados])
    m, t = achados[0]
    assert t.count(a) == n, (nome, t.count(a))
    t = t.replace(a, b)
    return h[:m.start(3)] + base64.b64encode(t.encode('utf-8')).decode() + h[m.end(3):]
