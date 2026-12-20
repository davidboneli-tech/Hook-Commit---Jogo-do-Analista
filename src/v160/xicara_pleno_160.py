"""Pedido do David, 18/12/2026: "coloca a xícara na mesa do pleno".

A mesa em L do pleno (mesa_de_canto_02, térreo) não tinha xícara. Entra uma "Xícara Hook Commit"
(modelo new37-119, a mesma xicara_branca que já existe em outra mesa), marcada com cargo "pleno":
aparece só quando o jogador é pleno, como o telefone, a pasta amarela e o porta-retrato dessa mesa.
Troca também a revisão do cenário: quem já jogou tem uma cópia do cenário guardada no navegador
e só recarrega o cenário embutido quando a revisão muda (a cópia antiga fica salva em hc-layout-before-reset-v1).
Posição: no tampo (y 0.75), entre o porta-retrato (12.45, 1.40) e a pasta amarela (12.40, 1.75).
"""
import json
import hcmod

ID = 'catalog-hc160-xicara-pleno'
MARCA = '"andares":{"terreo":'
PECA = {"id": ID, "x": 12.15, "y": 0.75, "z": 1.55, "giro": 1, "giroGraus": 90, "inclinacao": [0, 0],
        "escala": [1, 1, 1], "espelho": [False, False], "ref": [0, 0]}


def _mexe(t):
    i = t.index(MARCA) + len(MARCA)
    d = 0
    for j in range(i, len(t)):
        if t[j] == '{':
            d += 1
        elif t[j] == '}':
            d -= 1
            if d == 0:
                break
    o = json.loads(t[i:j + 1])
    assert 'mesa_de_canto_02' in o['nomes'].values() and ID not in o['nomes'], 'xícara: térreo inesperado'
    o['adicionados'].append({"id": ID, "modelo": "new37-119"})
    o['cargos'][ID] = 'pleno'
    o['nomes'][ID] = 'xicara_hook_commit_pleno'
    o['pecas'].append(PECA)
    novo = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    return t[:i] + novo + t[j + 1:]


REV_A = "revision='layout-david-202612072117710795'"
REV_B = "revision='layout-david-202612072117710795-x160'"


def aplicar(h):
    h = hcmod.editar(h, MARCA, _mexe, 'xícara na mesa do pleno')
    return hcmod.trocar(h, REV_A, REV_B, 'xícara: nova revisão do cenário')
