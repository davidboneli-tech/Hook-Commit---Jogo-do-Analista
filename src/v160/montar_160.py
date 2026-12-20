"""Monta a próxima build depois da 1.5.0 (pasta v160: correções do teste da 1.5.0; a versão final é decidida com o David).
uso: python montar_160.py base_1.4.0.html saida.html [pasta_dados_editor]
     python montar_160.py --sobre build_1.5.0_arquivo_unico.html saida.html   (rápido: aplica só os módulos novos)
1. monta a 1.5.0 do mesmo jeito (v142/montar_142.py)
2. tela da tarefa no modelo 1 "VS Code" (tela_tarefa_160.py), item 5 de teste_1.5.0_david.md
Depois: python ../computador_120/empacotar.py saida.html <versão> <pasta das builds>"""
import sys, os, subprocess, tempfile
aqui = os.path.dirname(os.path.abspath(__file__))
v142 = os.path.join(aqui, '..', 'v142')
v141 = os.path.join(aqui, '..', 'v141')
sys.path.insert(0, aqui); sys.path.insert(1, v141)
import hcmod; hcmod.BRUTO = True
if sys.argv[1] == '--sobre':
    src, dst = sys.argv[2:4]
    h = open(src, encoding='latin-1').read()
else:
    src, dst = sys.argv[1:3]
    tmp = os.path.join(tempfile.gettempdir(), 'hc160_base150.html')
    subprocess.check_call([sys.executable, '-X', 'utf8', os.path.join(v142, 'montar_142.py'), src, tmp] + sys.argv[3:4])
    h = open(tmp, encoding='latin-1').read(); os.remove(tmp)
import tela_tarefa_160
h = tela_tarefa_160.aplicar(h); print('tela da tarefa (modelo 1)')
import expediente_160
h = expediente_160.aplicar(h); print('caixa do Expediente, assunto novo e pergunta A/B/C')
import apresentacoes_160
h = apresentacoes_160.aplicar(h); print('apresentação uma vez só e Projeto Horizonte por fase')
import ecos_160
h = ecos_160.aplicar(h); print('134 mensagens de pedido com ecos')
import hookzap_janelas_160
h = hookzap_janelas_160.aplicar(h); print('HookZap preso às cenas (janelas)')
import hookzap_textos_160
h = hookzap_textos_160.aplicar(h); print('HookZap: textos novos das 16 histórias')
import xicara_pleno_160
h = xicara_pleno_160.aplicar(h); print('xícara na mesa do pleno')
import trocadilhos_160
h = trocadilhos_160.aplicar(h); print('menos trocadilho de dados nas falas')
import voltas_160
h = voltas_160.aplicar(h); print('voltas à mesa com falas próprias')
import retrato_helena_160
h = retrato_helena_160.aplicar(h); print('porta-retrato da Helena com aura e foto')
import rapidos_160
h = rapidos_160.aplicar(h); print('rápidos: relógio no computador, balão do tour, computador fechando')
import hookzap_digitando_160
h = hookzap_digitando_160.aplicar(h); print('HookZap: resposta em ~1 min real com escrevendo…')
import hookzap_escolhas_160
h = hookzap_escolhas_160.aplicar(h); print('HookZap: 366 escolhas do jogador reescritas')
import fotos_perto_160
h = fotos_perto_160.aplicar(h); print('fotos: o jogador anda até o objeto antes de ampliar')
import kombi_160
h = kombi_160.aplicar(h); print('kombi: foto nova da vitrine')
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
