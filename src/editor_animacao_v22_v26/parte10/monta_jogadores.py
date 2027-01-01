"""Põe os 6 jogadores juniores no editor: modelo, movimentos, textura do jogo, foto e a entrada em personagens.json.
Uso: python monta_jogadores.py pasta_de_trabalho pasta_com_game_player-xx-junior pasta_do_editor"""
import json, os, sys, shutil, re
from PIL import Image
O, G, E = sys.argv[1:4]
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes\players'
L = json.load(open(O + '/lista.json', encoding='utf-8'))
H = {'ma': (100, 'Jogador A', 'masculino_a/masculino_a_junior'), 'mb': (100, 'Jogador B', 'masculino_b/masculino_b_junior'), 'mc': (94.71, 'Jogador C', 'masculino_c/masculino_c_junior'),
     'fa': (100, 'Jogadora A', 'feminino_a/feminino_junior_a'), 'fb': (100, 'Jogadora B', 'feminino_b/feminino_junior_b'), 'fc': (100, 'Jogadora C', 'feminino_c/feminino_junior_c')}
N = [('typing', 'Teclar', '⌨️'), ('stand_to_sit', 'Sentar', '🪑'), ('sitting_idle', 'Sentado parado', '😌'), ('sit_to_stand', 'Levantar', '🧍'), ('walking', 'Andar', '🚶'), ('idle', 'Em pé parado', '🧍'), ('drinking', 'Beber', '☕'),
     ('looking_through_files_low', 'Procurar na gaveta de baixo', '🗄️'), ('sending_fax', 'Usar a xerox', '🖨️'), ('using_a_fax_machine', 'Usar a xerox', '🖨️'), ('maquina', 'Apertar os botões da máquina', '🥫'), ('pegar', 'Pegar a lata', '🥫')]
SLOTS = ['typing', 'idle', 'walk', 'drink', 'reach', 'sit', 'rise', 'procurar', 'drink_pe', 'xerox', 'botao']
f = E + '/personagens.json'; d = json.load(open(f, encoding='utf-8')); d['personagens'] = [p for p in d['personagens'] if not p['id'].startswith('jogador_')]
for i, movs in L.items():
    k = i[8:]; h, nome, pasta = H[k]; gp = f'player-{k}-junior'; dst = f'{E}/p/{i}'; os.makedirs(dst + '/clipes', exist_ok=True)
    m = json.load(open(f'{O}/out/{i}/modelo.json'))   # menos casas decimais (0,1 mm): o editor aceita no máximo 256 MB no total
    for g in m['geometries']:
        for at, n in (('position', 2), ('normal', 3), ('uv', 5), ('skinWeight', 4)): g['data']['attributes'][at]['array'] = [round(v, n) for v in g['data']['attributes'][at]['array']]
    json.dump(m, open(dst + '/modelo.json', 'w'), separators=(',', ':'))
    for c in movs: shutil.copyfile(f'{O}/out/{i}/clipes/{c}.json', f'{dst}/clipes/{c}.json')
    if k[0] == 'f':   # o beber vem da Lúcia, que usa salto: sobe o quadril para o pé ficar no chão
        fd = dst + '/clipes/drinking.json'; c = json.load(open(fd)); q = lambda c: next(t for t in c['tracks'] if t['name'] == 'mixamorigHips.position')['values']; v = q(c)
        up = q(json.load(open(dst + '/clipes/idle.json')))[1] - v[1]; v[1::3] = [round(y + up, 2) for y in v[1::3]]; json.dump(c, open(fd, 'w'), separators=(',', ':')); print('subiu', round(up, 2))
    im = Image.open(f'{G}/game_{gp}/texture.jpg').convert('RGB'); im.thumbnail((1024, 1024), Image.LANCZOS); im.save(dst + '/textura.jpg', quality=86)
    pd = os.path.join(B, *pasta.split('/')); a = [x for x in os.listdir(pd) if 'neutralidade' in x][0]; im = Image.open(os.path.join(pd, a)).convert('RGB'); w, hh = im.size; s = min(w, hh)
    im.crop(((w - s) // 2, 0, (w - s) // 2 + s, s)).resize((96, 96), Image.LANCZOS).save(dst + '/foto.jpg', quality=85)
    alt = json.load(open(f'{G}/game_{gp}/model.json', encoding='utf-8'))['height']
    v = next(t for t in json.load(open(dst + '/clipes/walking.json'))['tracks'] if t['name'] == 'mixamorigHips.position')['values'][1::3]
    # todos os movimentos num arquivo só (o editor já sabe ler p/<id>/pequenos.json)
    json.dump({c: json.load(open(f'{dst}/clipes/{c}.json')) for c in movs}, open(dst + '/pequenos.json', 'w'), separators=(',', ':'))
    d['personagens'].append({'id': i, 'nome': nome + ' (júnior)', 'jogo': 'você no jogo', 'escala': round(1.8729 * alt / 1.74 * 100 / h, 5), 'foto': True, 'pequenos': True, 'clips': [{'id': c, 'nome': n, 'em': e, 'orig': movs[c][1]} for c, n, e in N if c in movs], 'jogoId': gp, 'slots': SLOTS, 'quadril': round(sum(v) / len(v), 3)})
    print(i, d['personagens'][-1]['escala'], d['personagens'][-1]['quadril'], sum(os.path.getsize(os.path.join(r, x)) for r, _, q in os.walk(dst) for x in q) // 1024, 'KB')
json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
