"""Monta a build 1.5.0 (pasta v142: começou como 1.4.2; virou 1.5.0 em 13/12 porque saíram 15 tarefas do júnior) (arquivo único): tudo da 1.4.1 (v141/montar_141.py) + correções da 1.4.2.
uso: python montar_142.py base_1.4.0.html saida.html [pasta_dados_editor]
1. monta a 1.4.1 do mesmo jeito (mesma base 1.4.0 e mesma pasta de dados do editor)
2. mesa do pleno: barreira em L e clique na mesa nova (mesa_pleno_142.py) · computador travado no pleno
3. etapa 1 das anotações do David (etapa1_142.py): som ao continuar, entrega sem aceite, Helena × Camila, e-mails, tour
4. júnior sem 15 tarefas do começo (junior15_142.py), pedido do David 13/12
5. etapa 2: leitura e layout das tarefas, imagem ampliada, HookZap (etapa2_142.py)
6. etapa 3: objetos (bombonas, cafeteiras, porta do sênior, carrinho parado) (etapa3_142.py)
7. etapa 4: retratos dos prestadores, ação do jogador nos objetos, NPC sem atravessar a mesa ao levantar (etapa4_142.py)
Depois: python ../computador_120/empacotar.py saida.html 1.5.0 <pasta das builds>"""
import sys, os, subprocess, tempfile
src, dst = sys.argv[1:3]
dados = sys.argv[3:4]
aqui = os.path.dirname(os.path.abspath(__file__))
v141 = os.path.join(aqui, '..', 'v141')
tmp = os.path.join(tempfile.gettempdir(), 'hc142_base141.html')
subprocess.check_call([sys.executable, '-X', 'utf8', os.path.join(v141, 'montar_141.py'), src, tmp] + dados)
sys.path.insert(0, aqui); sys.path.insert(1, v141)
import hcmod; hcmod.BRUTO = True
h = open(tmp, encoding='latin-1').read(); os.remove(tmp)
import mesa_pleno_142
h = mesa_pleno_142.aplicar(h); print('mesa do pleno 1.4.2')
import etapa1_142
h = etapa1_142.aplicar(h); print('etapa 1 1.4.2')
import junior15_142
h = junior15_142.aplicar(h); print('júnior sem 15 tarefas')
import etapa2_142
h = etapa2_142.aplicar(h); print('etapa 2 1.4.2')
import etapa3_142
h = etapa3_142.aplicar(h); print('etapa 3 1.4.2')
import etapa4_142
h = etapa4_142.aplicar(h); print('etapa 4 1.4.2')
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
