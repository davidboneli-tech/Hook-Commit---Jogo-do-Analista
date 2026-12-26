"""1.4.1 · item 10 do teste da 1.4.0: o JOGADOR bebe café/água em pé na cafeteira e no bebedouro (06/12/2026).
Os players só tinham o 'drink' sentado (tronco do Drinking sobre as pernas do typing). Aqui sai o 'drink_pe':
o movimento do Drinking.fbx (Mixamo) aplicado ao corpo de cada player (bake_rt.py), com o clipe parado (idle)
da build como referência de tamanho e lugar (convert_novo.py).
Movimento: o Drinking.fbx do Marcos (homens) ou da Patrícia (mulheres), o mesmo para todos.
Corpo (mapa de UV): o primeiro .fbx da pasta do player que case 100% com o modelo da build
(se nenhum casar, o Player_*.fbx de um zip do Mixamo da pasta).
uso: python orq_beber_141.py S HTML_BASE [player ...]
Depois do convert_novo, mao_esq_141.py acrescenta a trilha da mão esquerda (maoE), que leva o copo.
saída: 11_codigo_fonte/v141/anim_beber/<player>/drink_pe.bin.gz + drink_pe.json + relatorio.json (lido por v141/player_beber_141.py)"""
import subprocess, sys, os, json, shutil, zipfile
S, HTML = sys.argv[1], sys.argv[2]
SO = sys.argv[3:]
BL = r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
PY = sys.executable
AQUI = os.path.dirname(os.path.abspath(__file__))
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes'
SAIDA = os.path.join(AQUI, '..', 'v141', 'anim_beber')
INI, FIM = os.environ.get('HC_INI', '1.5'), os.environ.get('HC_FIM', '6.5')   # o gole: a mão esquerda sobe 2,5 s e desce 5,5 s
PASTAS = {'ma': 'masculino_a/masculino_a_', 'mb': 'masculino_b/masculino_b_', 'mc': 'masculino_c/masculino_c_',
          'fa': 'feminino_a/feminino_%s_a', 'fb': 'feminino_b/feminino_%s_b', 'fc': 'feminino_c/feminino_%s_c'}
DRINK = {'m': os.path.join(B, 'marcos_vieira', 'Drinking.fbx'), 'f': os.path.join(B, 'patricia_leal', 'Drinking.fbx')}


def run(args, **kw):
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode: print('ERRO', args[:4], r.stdout[-800:], r.stderr[-800:]); raise SystemExit(1)
    return r.stdout


def pasta(p):
    _, k, nivel = p.split('-')
    f = PASTAS[k]
    return os.path.join(B, 'players', *((f % nivel) if '%s' in f else f + nivel).split('/'))


os.makedirs(S + r'\bk', exist_ok=True)
mods = S + r'\mods140'
if not os.path.exists(mods + r'\game__npc-models.mjs'):
    run([PY, '-I', os.path.join(AQUI, 'mods.py'), HTML, mods])
todos = ['player-%s-%s' % (k, n) for n in ('junior', 'pleno', 'senior') for k in PASTAS]
rel = {}
for p in todos:
    if SO and p not in SO: continue
    print('=====', p, flush=True)
    P = pasta(p)
    run([PY, '-I', os.path.join(AQUI, 'getclip.py'), mods + r'\game__npc-models.mjs', HTML, p, S + r'\game_' + p])
    if not os.path.exists(S + r'\uvmap_' + p + '_0.npy'):
        fbx = sorted((x for x in os.listdir(P) if x.lower().endswith('.fbx')), key=lambda x: (not x.startswith('Looking Through'), x))
        for f in fbx:   # alguns .fbx são só o movimento, sem corpo: passa para o próximo
            uv = S + r'\uv_' + p + '.bin'
            if os.path.exists(uv): os.remove(uv)
            r = subprocess.run([BL, '-b', '--factory-startup', '-P', os.path.join(AQUI, 'uvdump.py'), '--', os.path.join(P, f), uv], capture_output=True)
            if not os.path.exists(uv) or not os.path.getsize(uv): print(f, '-> sem corpo'); continue
            r = subprocess.run([PY, '-I', os.path.join(AQUI, 'uvmatch.py'), S, p, p], capture_output=True, text=True, encoding='utf-8', errors='replace')
            print(f, '->', (r.stdout.strip().splitlines() or ['erro'])[0], flush=True)
            if os.path.exists(S + r'\uvmap_' + p + '_0.npy'):
                rel.setdefault(p, {})['corpo'] = f; open(S + r'\pele_' + p + '.txt', 'w', encoding='utf-8').write(f); break
    if not os.path.exists(S + r'\uvmap_' + p + '_0.npy'):   # corpo só dentro de um zip do Mixamo (ex.: Basic Locomotion Pack do ma-sênior)
        for z in sorted(x for x in os.listdir(P) if x.lower().endswith('.zip')):
            with zipfile.ZipFile(os.path.join(P, z)) as zf:
                nomes = [n for n in zf.namelist() if n.lower().endswith('.fbx') and n.lower().startswith('player_')]
                if not nomes: continue
                zd = os.path.join(S, 'zip_' + p); os.makedirs(zd, exist_ok=True)
                f = os.path.join(zd, os.path.basename(nomes[0])); open(f, 'wb').write(zf.read(nomes[0]))
            uv = S + r'\uv_' + p + '.bin'
            if os.path.exists(uv): os.remove(uv)
            subprocess.run([BL, '-b', '--factory-startup', '-P', os.path.join(AQUI, 'uvdump.py'), '--', f, uv], capture_output=True)
            if not os.path.exists(uv): continue
            r = subprocess.run([PY, '-I', os.path.join(AQUI, 'uvmatch.py'), S, p, p], capture_output=True, text=True, encoding='utf-8', errors='replace')
            print(z, '->', (r.stdout.strip().splitlines() or ['erro'])[0], flush=True)
            if os.path.exists(S + r'\uvmap_' + p + '_0.npy'):
                rel.setdefault(p, {})['corpo'] = f; open(S + r'\pele_' + p + '.txt', 'w', encoding='utf-8').write(f); break
    if not os.path.exists(S + r'\uvmap_' + p + '_0.npy'): print('SEM MAPA EXATO', p); continue
    pele = open(S + r'\pele_' + p + '.txt', encoding='utf-8').read()
    anim = DRINK[p.split('-')[1][0]]   # o mesmo movimento para todos (o Drinking da pasta de alguns players é outro, mais curto)
    if not os.path.exists(S + r'\bk\%s_drink_pe.bin' % p):
        run([BL, '-b', '--factory-startup', '-P', os.path.join(AQUI, 'bake_rt.py'), '--', os.path.join(P, pele), anim, S + r'\bk\%s_drink_pe.bin' % p, '30'])
    env = dict(os.environ, HC_FONTE='Drinking: ' + os.path.basename(os.path.dirname(anim)))
    args = [PY, '-I', os.path.join(AQUI, 'convert_novo.py'), S, p, 'drink_pe'] + ([INI, FIM] if INI and FIM else [])
    print(run(args, env=env).strip())
    print(run([PY, '-I', os.path.join(AQUI, 'mao_esq_141.py'), S, p, 'drink_pe']).strip().splitlines()[0])   # o copo vai na mão esquerda
    od = os.path.join(SAIDA, p); os.makedirs(od, exist_ok=True)
    meta = json.load(open(os.path.join(S, 'out_' + p, 'model.json'), encoding='utf-8'))
    json.dump(meta['clips']['drink_pe'], open(os.path.join(od, 'drink_pe.json'), 'w', encoding='utf-8'))
    shutil.copy(os.path.join(S, 'out_' + p, 'drink_pe.bin.gz'), os.path.join(od, 'drink_pe.bin.gz'))
    r = json.load(open(os.path.join(S, 'out_' + p, 'relatorio.json')))
    r.update(corpo=pele, movimento=os.path.relpath(anim, B))
    json.dump(r, open(os.path.join(od, 'relatorio.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rel.setdefault(p, {}).update(r)
print(json.dumps(rel, ensure_ascii=False, indent=1))
print('FIM')
