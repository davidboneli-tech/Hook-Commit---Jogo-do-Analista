"""Igual ao montar_141.py, mas escolhe até qual etapa do pente fino aplicar (só para teste)."""
import sys, os, subprocess, tempfile
src, dst, ate = sys.argv[1], sys.argv[2], int(sys.argv[3])
aqui = r'G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte/v141'
sys.path.insert(0, aqui)
tmp = os.path.join(tempfile.gettempdir(), 'hc141_tour.html')
subprocess.check_call([sys.executable, '-I', os.path.join(aqui, 'patch_tour.py'), src, tmp])
import hcmod; hcmod.BRUTO = True
h = open(tmp, encoding='latin-1').read(); os.remove(tmp)
import player_beber_141, correcoes_141, pente_fino
h = player_beber_141.aplicar(h); h = correcoes_141.aplicar(h)
h = pente_fino.etapa1(h)
if ate >= 2: h = pente_fino.etapa2(h)
if ate >= 3: h = pente_fino.etapa3(h)
if ate >= 4: h = pente_fino.etapa4(h)
if ate >= 5: h = pente_fino.etapa5(h)
if ate >= 6: h = pente_fino.etapa6(h)
open(dst, 'w', encoding='latin-1', newline='').write(h); print('ok', ate, len(h))
if len(sys.argv) > 4 and sys.argv[4] == 'css':
    # etapa 5 só para comparar: grava a build SEM a etapa 5 e, ao lado, as trocas de CSS (original -> limpo)
    import json, pente_css
    trocas = []
    _, contas = pente_css.limpar(h, bruto=True, trocas=trocas)
    print('css', contas, len(trocas), 'estilos alterados')
    json.dump([{'pagina': p, 'original': a, 'novo': b} for p, a, b in trocas],
              open(os.path.join(os.path.dirname(dst) or '.', 'css_trocas.json'), 'w', encoding='utf-8'), ensure_ascii=False)
