"""1.4.0 · três gestos novos para os NPCs (pedido do David, 05/12/2026): concordar, gesto feliz com a mão, olhar para o lado.
Saem do "Gestures Pack Basic.zip" de cada NPC (Mixamo, movimento sem corpo) e entram no corpo do próprio NPC (bake_rt.py),
como os gestos sim/não da 1.1.2. A referência de tamanho e lugar é o clipe parado (idle) da build (convert_novo.py).
uso: python orq_gestos_140.py S HTML_BASE [npc ...]
saída: 11_codigo_fonte/v140/anim_gestos/<npc>/<clipe>.bin.gz + <clipe>.json (lido por v140/gestos_140.py)"""
import subprocess, sys, os, json, zipfile, shutil
S, HTML = sys.argv[1], sys.argv[2]
SO = sys.argv[3:]
BL = r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
PY = sys.executable
AQUI = os.path.dirname(os.path.abspath(__file__))
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes'
SAIDA = os.path.join(AQUI, '..', 'v140', 'anim_gestos')
GESTOS = {'concordar': 'acknowledging.fbx', 'feliz': 'happy hand gesture.fbx', 'olhar': 'look away gesture.fbx'}
# npc do jogo: (pasta no Drive, arquivo com corpo para o mapa de UV) — os mesmos do orq.py (a Lourdes não tem pacote de gestos)
NPCS = {'apoio1': ('Caio_apoio_1', 'Walking.fbx'), 'apoio2': ('Bianca_apoio_2', 'Drinking.fbx'), 'arnaldo': ('sr_arnaldo', 'walking.fbx'),
        'diego': ('diego_sampaio', 'walking.fbx'), 'eduardo': ('eduardo_ferraz', 'walking.fbx'), 'helena': ('helena_vasconcelos', 'Walking.fbx'),
        'marcos': ('marcos_vieira', 'walking.fbx'), 'patricia': ('patricia_leal', 'walking.fbx'), 'recepcionista': ('Camila_recepcionista', 'walking.fbx'),
        'renata': ('renata_campos', 'walking.fbx'), 'roberto': ('roberto_menezes', 'Walking.fbx'), 'secretaria': ('Lucia_secretaria', 'walking.fbx'),
        'sergio': ('sergio_batista', 'walking.fbx'), 'tereza': ('tereza_albuquerque', 'Walking.fbx')}


def run(args, **kw):
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode: print('ERRO', args[:4], r.stdout[-800:], r.stderr[-800:]); raise SystemExit(1)
    return r.stdout


os.makedirs(S + r'\bk', exist_ok=True)
mods = S + r'\mods140'
if not os.path.exists(mods + r'\game__npc-models.mjs'):
    run([PY, '-I', os.path.join(AQUI, 'mods.py'), HTML, mods])
rel = {}
for npc, (pasta, pele) in NPCS.items():
    if SO and npc not in SO: continue
    print('=====', npc, flush=True)
    P = os.path.join(B, pasta)
    zs = [f for f in os.listdir(P) if f.startswith('Gestures Pack') and f.endswith('.zip')]
    assert zs, 'sem pacote de gestos: ' + pasta
    gdir = os.path.join(S, 'gestos140', npc); os.makedirs(gdir, exist_ok=True)
    with zipfile.ZipFile(os.path.join(P, zs[0])) as z:
        for f in GESTOS.values():
            nome = [n for n in z.namelist() if os.path.basename(n) == f][0]
            open(os.path.join(gdir, f), 'wb').write(z.read(nome))
    run([PY, '-I', os.path.join(AQUI, 'getclip.py'), mods + r'\game__npc-models.mjs', HTML, npc, S + r'\game_' + npc])
    if not os.path.exists(S + r'\uvmap_' + npc + '_0.npy'):
        run([BL, '-b', '--factory-startup', '-P', os.path.join(AQUI, 'uvdump.py'), '--', os.path.join(P, pele), S + r'\uv_' + npc + '.bin'])
        print(run([PY, '-I', os.path.join(AQUI, 'uvmatch.py'), S, npc, npc]).strip().splitlines()[0])
    if not os.path.exists(S + r'\uvmap_' + npc + '_0.npy'): print('SEM MAPA EXATO', npc); continue
    od = os.path.join(SAIDA, npc); os.makedirs(od, exist_ok=True)
    for clip, f in GESTOS.items():
        run([BL, '-b', '--factory-startup', '-P', os.path.join(AQUI, 'bake_rt.py'), '--', os.path.join(P, pele), os.path.join(gdir, f), S + r'\bk\%s_%s.bin' % (npc, clip), '30'])
        env = dict(os.environ, HC_FONTE='Gestures Pack: ' + f[:-4])
        print(run([PY, '-I', os.path.join(AQUI, 'convert_novo.py'), S, npc, clip], env=env).strip())
        meta = json.load(open(os.path.join(S, 'out_' + npc, 'model.json'), encoding='utf-8'))
        json.dump(meta['clips'][clip], open(os.path.join(od, clip + '.json'), 'w', encoding='utf-8'))
        shutil.copy(os.path.join(S, 'out_' + npc, clip + '.bin.gz'), os.path.join(od, clip + '.bin.gz'))
        rel.setdefault(npc, {})[clip] = json.load(open(os.path.join(S, 'out_' + npc, 'relatorio.json')))
json.dump(rel, open(os.path.join(SAIDA, 'relatorio.json'), 'w'), indent=1)
print('FIM')
