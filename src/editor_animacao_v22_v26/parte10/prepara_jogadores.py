"""Junta os FBX dos 6 jogadores juniores e dos movimentos que o jogo usa neles. Uso: python prepara_jogadores.py pasta_de_trabalho
Os movimentos são os mesmos de ferramentas_animacao/orq_jogador_170.py e orq_beber_141.py.
Menos o beber das mulheres: o Drinking da Patrícia (trocado em 03/12) leva a mão à orelha; aqui vai o da Lúcia, que o David aprovou."""
import os, sys, json, shutil
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes'
O = sys.argv[1]; J = lambda *a: os.path.join(*a)
def mov(s):
    d = 'marcos_vieira' if s == 'm' else 'patricia_leal'; pj = 'players/masculino_c/masculino_c_junior' if s == 'm' else 'players/feminino_a/feminino_junior_a'
    return {'typing': d + '/Typing.fbx', 'stand_to_sit': d + '/Stand To Sit.fbx', 'sitting_idle': d + '/Sitting Idle.fbx', 'sit_to_stand': d + '/Sit To Stand.fbx',
            'walking': (d if s == 'm' else pj) + '/walking.fbx', 'idle': pj + ('/Standard Idle.fbx' if s == 'm' else '/Idle stand.fbx'), 'drinking': ('marcos_vieira' if s == 'm' else 'Lucia_secretaria') + '/Drinking.fbx',
            'xerox': d + ('/Sending Fax.fbx' if s == 'm' else '/Using A Fax Machine.fbx'), 'maquina': 'Caio_apoio_1/Entering Code - Servidor.fbx', 'pegar': pj + '/Picking Up Object.fbx'}
JOG = {'jogador_ma': 'masculino_a/masculino_a_junior', 'jogador_mb': 'masculino_b/masculino_b_junior', 'jogador_mc': 'masculino_c/masculino_c_junior',
       'jogador_fa': 'feminino_a/feminino_junior_a', 'jogador_fb': 'feminino_b/feminino_junior_b', 'jogador_fc': 'feminino_c/feminino_junior_c'}
lista = {}
for s in 'mf':
    for c, f in mov(s).items(): shutil.copyfile(J(B, *f.split('/')), J(O, 'fbx', f'{s}_{c}.fbx'))
for i, p in JOG.items():
    s = i[8]; shutil.copyfile(J(B, 'players', *p.split('/'), 'Looking Through Files Low.fbx'), J(O, 'fbx', i + '.fbx'))
    m = {('sending_fax' if s == 'm' else 'using_a_fax_machine') if c == 'xerox' else c: [f'{s}_{c}.fbx', os.path.basename(f)] for c, f in mov(s).items()}
    m['looking_through_files_low'] = [i + '.fbx', 'Looking Through Files Low.fbx']; lista[i] = m
json.dump(lista, open(J(O, 'lista.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({k: len(v) for k, v in lista.items()})
