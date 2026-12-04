"""1.4.0 · 2.7: monta glb.json (os .glb importados no editor de cenário) para o editor_dados.py embutir no jogo.
uso: python glb_140.py pasta_dados
Lê pasta_dados/extras.json (lista "glb" do editor: id, nome, cat) e procura cada arquivo pelo nome em
03_modelos_3d_e_animacoes/03_objetos_3_d/objetos_para_incluir (são os mesmos arquivos enviados ao editor on-line).
Grava pasta_dados/glb.json = {id: {nome, cat, b64}}. Para se algum não for achado."""
import base64, json, os, sys

aqui = os.path.dirname(os.path.abspath(__file__))
ORIGEM = os.path.normpath(os.path.join(aqui, '..', '..', '03_modelos_3d_e_animacoes', '03_objetos_3_d', 'objetos_para_incluir'))


def montar(pasta):
    extras = json.load(open(os.path.join(pasta, 'extras.json'), encoding='utf-8'))
    achados = {}
    for raiz, _, arqs in os.walk(ORIGEM):
        for a in arqs:
            if a.lower().endswith('.glb'):
                achados.setdefault(a.lower(), os.path.join(raiz, a))
    out, falta = {}, []
    for g in extras.get('glb') or []:
        f = achados.get(str(g.get('nome', '')).lower())
        if not f:
            falta.append(g.get('nome'))
            continue
        out[g['id']] = {'nome': g['nome'], 'cat': g.get('cat') or '📁 Importados',
                        'b64': base64.b64encode(open(f, 'rb').read()).decode()}
        print('glb', g['id'], os.path.relpath(f, ORIGEM), os.path.getsize(f))
    assert not falta, 'não achei: %s' % falta
    json.dump(out, open(os.path.join(pasta, 'glb.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return out


if __name__ == '__main__':
    montar(sys.argv[1])
