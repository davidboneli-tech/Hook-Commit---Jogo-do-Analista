"""1.7.1 · cenário salvo pelo David no editor em 26/12/2026, 12h05 (dados_editor_20261226_1205), e a mesa de cada cargo (item 42).
Júnior: mesa reta. Pleno: mesa em L, com telefone, porta-retrato e a xícara Hook & Commit. Sênior: volta a mesa reta, arrumada como no júnior.
Cargos novos: so_pleno (só pleno) e menos_pleno (júnior e sênior).
Item 46: a barreira da mesa do computador antigo passa a ter o tamanho da mesa; a frente do rack fica livre. A mesa não sai do lugar."""
import json, os
import hcmod, dados_editor_141, cenario_170, xicara_pleno_160 as xic

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados_editor_20261226_1205')
SO_PLENO = ('catalog-1796344184457-djypf', 'catalog-1796344743371-6degn', 'catalog-1791787357088-vbwr7', 'catalog-1796345180588-9po77', 'catalog-1796345036619-8cczk')
MENOS_PLENO = ('catalog-1791948928177-i3eaj', 'catalog-1791948989457-xrvm4', 'catalog-1796344957387-1mdvi')


def aplicar(h):
    velho = cenario_170._lay(h)[0]; h = dados_editor_141.aplicar(h, PASTA); novo, i, f = cenario_170._lay(h)
    novo['npcs']['Diarista']['aparencia'] = velho['npcs']['Diarista']['aparencia']; B = novo['andares']['terreo']
    for p in SO_PLENO:
        assert p in B['nomes'], p; B['cargos'][p] = 'so_pleno'
        if p in B['excluidas']: B['excluidas'].remove(p)
    for p in MENOS_PLENO: assert p in B['nomes'], p; B['cargos'][p] = 'menos_pleno'
    assert xic.ID not in B['nomes']; B['adicionados'].append({'id': xic.ID, 'modelo': 'new37-119'}); B['cargos'][xic.ID] = 'so_pleno'; B['nomes'][xic.ID] = 'xicara_hook_commit_pleno'; B['pecas'].append(xic.PECA)
    h = h[:i] + json.dumps(novo, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[f:]
    r = __import__('re').search(r"revision='(layout-david-\d+)'", h); h = h[:r.end(1)] + '171' + h[r.end(1):]   # revisão própria: o cenário guardado no navegador é trocado
    h = hcmod.trocar(h, "c==='pleno'?l!=='junior':", "c==='pleno'?l!=='junior':c==='so_pleno'?l==='pleno':c==='menos_pleno'?l!=='pleno':", '#42 cargos novos')
    h = hcmod.trocar(h, "['junior','ate_pleno','pleno','senior'].includes(cv)", "['junior','ate_pleno','pleno','senior','so_pleno','menos_pleno'].includes(cv)", '#42 cargos novos aceitos ao abrir o cenário')
    return hcmod.trocar(h, "if(p.obsFino)obsFinoAjuste(p,tgt);", "if(p.obsFino)obsFinoAjuste(p,tgt);if(p.name==='mesa_computador_antigo_cadeira')tgt[0]=Math.max(tgt[0],tgt[2]-.95);   /* [1.7.1] #46 */\n", '#46 barreira do computador antigo')
