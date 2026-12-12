"""Monta a build 1.4.1 (arquivo único) a partir da 1.4.0 arquivo único (_base_montagem/base_1.4.0_arquivo_unico.html).
uso: python montar_141.py base_1.4.0.html saida.html [pasta_dados_editor]
1. tour do computador (v141/tour.js e tour.css) entra no lugar do da 1.4.0 (patch_tour troca a versão anterior)
2. (se der a pasta) o que o David salvou no editor depois da 1.4.0 (dados_editor_141.py; a pasta sai do copia_para_dados.py)
3. beber em pé dos players (player_beber_141.py, clipes de anim_beber/)
4. correções do teste do David (correcoes_141.py)
5. pente fino no código (pente_fino.py; levantamento em 01_documentacao/pente_fino_codigo_1.4.1.md)
Depois: python ../computador_120/empacotar.py saida.html 1.4.1 <pasta das builds>"""
import sys, os, subprocess, tempfile
src, dst = sys.argv[1:3]
dados = sys.argv[3] if len(sys.argv) > 3 else None
aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, aqui)
tmp = os.path.join(tempfile.gettempdir(), 'hc141_tour.html')
subprocess.check_call([sys.executable, os.path.join(aqui, 'patch_tour.py'), src, tmp]); print('tour')
import hcmod; hcmod.BRUTO = True   # 1 byte por letra (ver hcmod.bruto)
h = open(tmp, encoding='latin-1').read(); os.remove(tmp)
if dados:
    import dados_editor_141
    h = dados_editor_141.aplicar(h, dados); print('dados do editor', dados)
import player_beber_141
h = player_beber_141.aplicar(h)
import correcoes_141
h = correcoes_141.aplicar(h); print('correções 1.4.1')
import pente_fino
h = pente_fino.aplicar(h); print('pente fino')
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
