"""1.4.0 · sentar e levantar do sofá de verdade para todos os NPCs (David, 05/12/2026: "essa animação de sentar no sofá tá feia").
Mixamo "Stand To Sit" e "Sit To Stand" da pasta de cada NPC (FBX com corpo) -> bake.py -> convert_sit.py (encaixa no idle e no drink).
Os clipes se chamam sofa_sit e sofa_rise: "sit" e "rise" já existem na Helena (cadeira da mesa dela) e não podem ser trocados.
uso: python orq_sofa_140.py S [npc ...]
  S = a mesma pasta do orq_gestos_140.py (game_<npc>/, uvmap_<npc>_0.npy e out_<npc>/relatorio.json com a escala)
saída: 11_codigo_fonte/v140/anim_sofa/<npc>/sofa_sit.* e sofa_rise.* (lidos por v140/gestos_140.py e gestos_editor.py com HC_PASTA=anim_sofa)"""
import subprocess, sys, os, json, shutil
import numpy as np
S = sys.argv[1]; SO = sys.argv[2:]
BL = r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
PY = sys.executable
AQUI = os.path.dirname(os.path.abspath(__file__))
B = r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\03_modelos_3d_e_animacoes\02_personagens_e_animacoes'
SAIDA = os.path.join(AQUI, '..', 'v140', 'anim_sofa')
PASTAS = {'apoio1': 'Caio_apoio_1', 'apoio2': 'Bianca_apoio_2', 'arnaldo': 'sr_arnaldo', 'diego': 'diego_sampaio', 'eduardo': 'eduardo_ferraz',
          'helena': 'helena_vasconcelos', 'marcos': 'marcos_vieira', 'patricia': 'patricia_leal', 'recepcionista': 'Camila_recepcionista',
          'renata': 'renata_campos', 'roberto': 'roberto_menezes', 'secretaria': 'Lucia_secretaria', 'sergio': 'sergio_batista', 'tereza': 'tereza_albuquerque'}


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode: print('ERRO', args[:4], r.stdout[-800:], r.stderr[-800:]); raise SystemExit(1)
    return r.stdout


def fbx(pasta, *nomes):
    t = {f.lower().replace('_', ' '): f for f in os.listdir(pasta)}
    for n in nomes:
        if n.lower() in t: return os.path.join(pasta, t[n.lower()])
    raise SystemExit('sem ' + nomes[0] + ' em ' + pasta)


rel = {}
for npc, pasta in PASTAS.items():
    if SO and npc not in SO: continue
    P = os.path.join(B, pasta); od = os.path.join(SAIDA, npc); os.makedirs(od, exist_ok=True)
    esc = json.load(open(os.path.join(S, 'out_' + npc, 'relatorio.json')))['escala']
    nv = int(np.load(os.path.join(S, 'uvmap_%s_0.npy' % npc)).max()) + 1   # vértices do FBX que o jogo usa
    for clip, nome in (('sit', 'Stand To Sit.fbx'), ('rise', 'Sit To Stand.fbx')):
        bk = os.path.join(S, 'bk', '%s_%s.bin' % (npc, clip))
        run([BL, '-b', '--factory-startup', '-P', os.path.join(AQUI, 'bake.py'), '--', fbx(P, nome), bk, '30'])
        info = json.load(open(bk + '.json')); total = sum(n for _, n in info['meshes'])
        assert total == nv, (npc, clip, 'o FBX não tem o mesmo corpo do jogo', total, nv)
        print(run([PY, '-I', os.path.join(AQUI, 'convert_sit.py'), S, npc, clip, str(esc)]).strip(), flush=True)
        for ext in ('.bin.gz', '.json'):
            dst = os.path.join(od, 'sofa_' + clip + ext)
            if ext == '.json':
                c = json.load(open(os.path.join(S, 'out_' + npc, clip + '.json'), encoding='utf-8')); c['file'] = 'sofa_' + clip + '.bin.gz'
                json.dump(c, open(dst, 'w', encoding='utf-8'))
            else: shutil.copy(os.path.join(S, 'out_' + npc, clip + ext), dst)
        rel.setdefault(npc, {})[clip] = json.load(open(os.path.join(S, 'out_' + npc, 'relatorio_' + clip + '.json')))
    old = os.path.join(SAIDA, 'relatorio.json'); tudo = json.load(open(old)) if os.path.exists(old) else {}
    tudo.update(rel); json.dump(tudo, open(old, 'w'), indent=1)
print('FIM')
