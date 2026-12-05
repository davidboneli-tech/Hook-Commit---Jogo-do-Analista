"""Monta a build 1.4.0 (arquivo único) a partir da 1.3.1 com o cargo (t131c / base_1.3.1_arquivo_unico.html).
uso: python montar_140.py base.html saida.html [pasta_dados_editor]
Parte A: tour, promoção, Painel BI (v140/patch_*.py) + motores do editor (vida, luz, embutidos, bichos, nomes) + Bianca andando.
Parte B (se a pasta de dados do editor for dada): o que o editor de cenário e o de animação gravaram (editor_dados.py).
Cada passo confere o que trocou e para se algo não bater."""
import sys, os, subprocess, tempfile, shutil
src, dst = sys.argv[1:3]
dados_editor = sys.argv[3] if len(sys.argv) > 3 else None
aqui = os.path.dirname(os.path.abspath(__file__))
ed = os.path.join(aqui, '..', 'editor_separado')
sys.path[:0] = [aqui, ed]
PY = sys.executable
tmp = tempfile.mkdtemp(prefix='hc140_')

def roda(script, a, b):
    print('>>', os.path.basename(script), flush=True)
    subprocess.check_call([PY, script, a, b])

# 1. novidades em scripts próprios (cada um lê e grava o arquivo inteiro)
a = src
for i, s in enumerate(['patch_tour.py', 'patch_promo.py', 'patch_bi.py']):
    b = os.path.join(tmp, 'p%d.html' % i); roda(os.path.join(aqui, s), a, b); a = b
h = open(a, encoding='utf-8').read()

# 2. motores que o editor usa (o jogo precisa deles para mostrar o que o editor grava)
import cargo_motor, embutidos_motor, bichos_motor, vida_motor, luz_motor, nomes_snake
if 'root.hcCargo=' not in h: h = cargo_motor.patch_motor(h); print('cargo')
h = embutidos_motor.patch_motor(h); print('embutidos')
h = bichos_motor.patch_motor(h); print('bichos')
h = vida_motor.patch_motor(h); print('vida')
h = luz_motor.patch_motor(h); print('luz')
h = nomes_snake.patch_regras(h); print('nomes')

# 2b. correções da lista da 1.4.0 (escurecer 17h, player C, barreira da Lourdes, aviso do depósito...)
import correcoes_140
h = correcoes_140.aplicar(h); print('correções')

# 2b1. revisão das tarefas (gabaritos, datas, donos) e da história (cronologia, mistérios, afinidade, licença da Helena)
import tarefas_140, historia_140
h = tarefas_140.aplicar(h); print('tarefas')
h = historia_140.aplicar(h); print('história')
import retratos_140
h = retratos_140.aplicar(h); print('retratos')
import porta_140
h = porta_140.aplicar(h); print('gesto da porta')

# 2b2. vídeo final do David + foto de boas-vindas da aparência do jogador (video_final/)
import video_final_140
h = video_final_140.aplicar(h); print('vídeo final')
import creditos_140
h = creditos_140.aplicar(h); print('créditos do rato')   # Mewn, CC-BY 4.0

# 2c. animações de NPC refeitas (anim_npc/<npc>/: model.json, <clip>.bin.gz) trocam os arquivos embutidos (mesma conta do assemble.py)
import re, base64
anim = os.path.join(aqui, 'anim_npc')
if os.path.isdir(anim):
    i = h.index('"game/npc-models.mjs":"data:text/javascript;base64,') + len('"game/npc-models.mjs":"data:text/javascript;base64,')
    mods = base64.b64decode(h[i:h.index('"', i)]).decode('utf-8')
    for npc in sorted(os.listdir(anim)):
        keys = dict(re.findall(r'"/game/npcs/' + npc + r'/([^"]+)":\("data:[^;]+;base64,"\+hcDado\("([0-9a-f]+)"\)\)', mods))
        keys.update(re.findall(r'"/game/npcs/' + npc + r'/([^"]+)":\["[^"]+","([0-9a-f]+)"\]', mods))   # formato novo (hcFilesSrc)
        for f in sorted(os.listdir(os.path.join(anim, npc))):
            if f == 'relatorio.json': continue
            k = keys[f]; tag = 'id="hcd-' + k + '">'; a0 = h.index(tag) + len(tag); a1 = h.index('</script>', a0)
            h = h[:a0] + base64.b64encode(open(os.path.join(anim, npc, f), 'rb').read()).decode() + h[a1:]
            print('animação', npc, f)

# 2d. animação "procurar" dos seis players júnior (anim_player/<player>/), para a gaveta de baixo do arquivo de aço
import player_procurar_140
h = player_procurar_140.aplicar(h)
import gestos_140
h = gestos_140.aplicar(h)   # 05/12: concordar, feliz, olhar (Gestures Pack) para a aba Vida e as conversas
h = gestos_140.aplicar(h, 'anim_sofa')   # 05/12: sentar e levantar do sofá de verdade (Stand To Sit / Sit To Stand)

# 3. parte B: dados do editor
if dados_editor:
    import editor_dados, glb_140
    if not os.path.exists(os.path.join(dados_editor, 'glb.json')):
        glb_140.montar(dados_editor)   # 2.7: .glb importados no editor (copa, estante vermelha, rato)
    h = editor_dados.aplicar(h, dados_editor); print('dados do editor')
    import gaveta_140
    h = gaveta_140.aplicar(h); print('gavetas do arquivo de aço')   # 04/12: cima (NPCs) e baixo (jogadores), 30 cm
    import conversa_140
    h = conversa_140.aplicar(h)   # 04/12: na conversa o NPC para de teclar e vira para o jogador
    import maos_140
    h = maos_140.aplicar(h, dados_editor)   # 04/12: objeto na mão (equipe/maos → maos.json): celular da Helena, caneta da Bianca
    import fotos_140
    h = fotos_140.aplicar(h, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fotos_retratos'))   # 04/12: fotos nos porta-retratos (5f.1)

# depois dos dados do editor: o trecho da cadeira entra no meio da âncora do catálogo .glb (editor_dados)
import cadeira_140
h = cadeira_140.aplicar(h); print('mesa antiga sem a cadeira')   # 05/12: sala dos servidores

open(dst, 'w', encoding='utf-8', newline='').write(h)
shutil.rmtree(tmp, ignore_errors=True)
print('ok', dst, len(h))
