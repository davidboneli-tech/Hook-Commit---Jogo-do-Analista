"""Orquestra a conversão das animações Mixamo de todos os NPCs para a 1.1.2.
uso: python orq.py S HTML_BASE [npc ...]   (sem npc = todos)"""
import subprocess, sys, os, json, glob
S, HTML = sys.argv[1], sys.argv[2]
SO = sys.argv[3:]
BL = r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
PY = sys.executable
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes'
G = S + r'\audit\gestos'
W = {'typing': '6:10', 'fala_pe': '4:8', 'celular_pe': '4:8', 'drink_pe': '4:8', 'procurar': '3:10', 'xerox': '4:8', 'idle': '4:8', 'walk': '0:0', 'sim': 'full:0', 'nao': 'full:0'}
GEST = {'sim': 'head nod yes.fbx', 'nao': 'shaking head no.fbx', 'idle': 'weight shift.fbx'}
# npc do jogo: (pasta, pasta dos gestos, arquivo com corpo p/ o mapa de UV, {clipe: arquivo}, arquivo do andar só p/ escala)
NPCS = {
 'apoio1': ('Caio_apoio_1', 'Caio_apoio_1', 'Walking.fbx', {'walk': 'Walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Sending Fax.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'apoio2': ('Bianca_apoio_2', 'Bianca_apoio_2', 'Drinking.fbx', {'walk': 'walking_1.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Searching Files High.fbx', 'xerox': 'Using A Fax Machine.fbx', 'idle': 'Standing Idle.fbx', 'sim': 'G', 'nao': 'G'}, None),
 'arnaldo': ('sr_arnaldo', 'sr_arnaldo', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'drink_pe': 'Drinking.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'diarista': ('Lourdes_diarista', None, 'Talking On Phone.fbx', {'celular_pe': 'Talking On Phone.fbx'}, 'walking.fbx'),
 'diego': ('diego_sampaio', 'diego_sampaio', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Sending Fax.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'eduardo': ('eduardo_ferraz', 'eduardo_ferraz', 'walking.fbx', {'sim': 'G', 'nao': 'G', 'idle': 'G'}, 'walking.fbx'),
 'helena': ('helena_vasconcelos', 'helena_vasconcelos', 'Walking.fbx', {'walk': 'Walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Using A Fax Machine.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'marcos': ('marcos_vieira', 'marcos_vieira', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Sending Fax.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'patricia': ('patricia_leal', 'patricia_leal', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone (1).fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Using A Fax Machine.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'recepcionista': ('Camila_recepcionista', 'recepcionista', 'walking.fbx', {'sim': 'G', 'nao': 'G', 'idle': 'G'}, 'walking.fbx'),
 'renata': ('renata_campos', 'renata_campos', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Using A Fax Machine.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'roberto': ('roberto_menezes', 'roberto_menezes', 'Walking.fbx', {'walk': 'Walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Sending Fax.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'secretaria': ('Lucia_secretaria', 'Lucia_secretaria', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Using A Fax Machine.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'sergio': ('sergio_batista', 'sergio_batista', 'walking.fbx', {'walk': 'walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Sending Fax.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
 'tereza': ('tereza_albuquerque', 'tereza_albuquerque', 'Walking.fbx', {'walk': 'Walking.fbx', 'typing': 'Typing.fbx', 'fala_pe': 'Talking At Watercooler.fbx', 'celular_pe': 'Talking On A Cell Phone.fbx', 'drink_pe': 'Drinking.fbx', 'procurar': 'Using A Filing Cabinet.fbx', 'xerox': 'Using A Fax Machine.fbx', 'sim': 'G', 'nao': 'G', 'idle': 'G'}, None),
}
def run(args, **kw):
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode: print('ERRO', args[:4], r.stdout[-800:], r.stderr[-800:]); raise SystemExit(1)
    return r.stdout
os.makedirs(S + r'\bk', exist_ok=True)
rel = {}
for npc, (pasta, pg, pele, clips, andar_escala) in NPCS.items():
    if SO and npc not in SO: continue
    tag = 'v2_' + npc; P = os.path.join(B, pasta)
    import shutil; shutil.rmtree(S + r'\out_' + npc, ignore_errors=True)
    print('=====', npc, flush=True)
    run([PY, '-I', S + r'\getclip.py', S + r'\mods\game__npc-models.mjs', HTML, npc, S + r'\game_' + npc])
    run([BL, '-b', '--factory-startup', '-P', S + r'\uvdump.py', '--', os.path.join(P, pele), S + r'\uv_' + tag + '.bin'])
    out = run([PY, '-I', S + r'\uvmatch.py', S, tag, npc]); print(out.strip().splitlines()[0])
    if not os.path.exists(S + r'\uvmap_' + tag + '_0.npy'): print('SEM MAPA EXATO', npc); continue
    todos = dict(clips)
    if 'walk' not in todos: todos['walk'] = andar_escala   # só para a escala
    for clip, f in todos.items():
        dst = S + r'\bk\%s_%s.bin' % (tag, clip)
        if f == 'G':
            run([BL, '-b', '--factory-startup', '-P', S + r'\bake_rt.py', '--', os.path.join(P, pele), os.path.join(G, pg, GEST[clip]), dst, '30'])
        else:
            run([BL, '-b', '--factory-startup', '-P', S + r'\bake.py', '--', os.path.join(P, f), dst, '30'])
    specs = ['%s:%s' % (c, W[c]) for c in clips]
    env = dict(os.environ, HC_VERSAO='1.1.2')
    out = run([PY, '-I', S + r'\convert.py', S, npc, tag] + specs, env=env); print(out)
    rel[npc] = json.load(open(S + r'\out_' + npc + r'\relatorio.json'))
json.dump(rel, open(S + r'\relatorio_112.json', 'w'), indent=1)
print('FIM')
