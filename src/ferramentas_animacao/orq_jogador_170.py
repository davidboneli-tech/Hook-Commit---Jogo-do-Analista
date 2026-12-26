"""1.7.0 · movimentos novos dos 18 jogadores (6 aparências x 3 níveis), 26/12/2026. Assa (bake_varios_170) e converte (conv_jogador_170).
uso: python orq_jogador_170.py S [player ...]   S = pasta com game_<player>/ (model.json, idle, typing) da build
saída: v170/anim_jogador/<player>/"""
import subprocess, sys, os, json, zipfile, glob
S = sys.argv[1]; AQUI = os.path.dirname(os.path.abspath(__file__)); BL = r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes'
F = {'ma': 'masculino_a/masculino_a_%s', 'mb': 'masculino_b/masculino_b_%s', 'mc': 'masculino_c/masculino_c_%s', 'fa': 'feminino_a/feminino_%s_a', 'fb': 'feminino_b/feminino_%s_b', 'fc': 'feminino_c/feminino_%s_c'}
J = lambda *a: os.path.join(B, *a)
MC = ('players', 'masculino_c', 'masculino_c_junior')
os.makedirs(S + '/bk', exist_ok=True)
for p in sys.argv[2:] or ['player-%s-%s' % (k, n) for n in ('junior', 'pleno', 'senior') for k in F]:
    _, k, n = p.split('-'); P = J('players', *(F[k] % n).split('/'))
    corpo = json.load(open(os.path.join(AQUI, '..', 'v141', 'anim_beber', p, 'relatorio.json'), encoding='utf-8'))['corpo']
    if os.path.isabs(corpo):   # corpo dentro de um zip do Mixamo
        nome = os.path.basename(corpo); pele = os.path.join(S, 'zip_' + p, nome)
        for z in glob.glob(P + '/*.zip'):
            with zipfile.ZipFile(z) as zf:
                a = [x for x in zf.namelist() if os.path.basename(x) == nome]
                if a: os.makedirs(os.path.dirname(pele), exist_ok=True); open(pele, 'wb').write(zf.read(a[0])); break
    else: pele = os.path.join(P, corpo)
    h = 'marcos_vieira' if k[0] == 'm' else 'patricia_leal'
    mov = {'xerox': J(h, 'Sending Fax.fbx' if k[0] == 'm' else 'Using A Fax Machine.fbx'), 'sit': J(h, 'Stand To Sit.fbx'), 'rise': J(h, 'Sit To Stand.fbx'), 'fica': J(h, 'Sitting Idle.fbx'),
           'botao': J('Caio_apoio_1', 'Entering Code - Servidor.fbx'),
           'pegar': J(*MC, 'Picking Up Object.fbx') if k[0] == 'm' else J('players', 'feminino_a', 'feminino_junior_a', 'Picking Up Object.fbx')}
    if n != 'junior': mov['procurar'] = J('players', *(F[k] % 'junior').split('/'), 'Looking Through Files Low.fbx')
    if os.environ.get('HC_SO'): mov = {c: mov[c] for c in ('botao', 'pegar')}
    r = subprocess.run([BL, '-b', '--factory-startup', '-t', '1', '-P', os.path.join(AQUI, 'bake_varios_170.py'), '--', pele, f'{S}/uv_{p}.bin'] + [f'{S}/bk/{p}_{c}.bin={f}' for c, f in mov.items()], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.stdout.count('BAKE') != len(mov): print(p, 'ERRO', r.stdout[-600:], r.stderr[-900:], flush=True); continue
    r = subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'conv_jogador_170.py'), S, p, os.path.join(AQUI, '..', 'v170', 'anim_jogador', p)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.stdout.strip() or r.stderr[-900:], flush=True)
    for c in mov:
        if p != 'player-ma-junior':
            try: os.remove(f'{S}/bk/{p}_{c}.bin')
            except OSError: pass
