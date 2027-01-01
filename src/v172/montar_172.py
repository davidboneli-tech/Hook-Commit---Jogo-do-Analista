"""Monta a 1.7.2 por cima do arquivo único da 1.7.1.
uso: python montar_172.py --sobre 1.7.1_arquivo_unico.html saida.html
Depois: python ../computador_120/empacotar.py saida.html 1.7.2 <pasta das builds>"""
import importlib, os, sys
aqui = os.path.dirname(os.path.abspath(__file__))
for i, p in enumerate((aqui, os.path.join(aqui, "..", "v171"), os.path.join(aqui, '..', 'v170'), os.path.join(aqui, '..', 'v160'), os.path.join(aqui, '..', 'v141'), os.path.join(aqui, '..', 'proxima_versao'))): sys.path.insert(i, p)
VERSAO = os.environ['HC_VERSAO'] = '1.7.2'
import hcmod; hcmod.BRUTO = True
assert sys.argv[1] == '--sobre'
src, dst = sys.argv[2:4]
h = open(src, encoding='latin-1').read()
for modulo in ("tamanho_172", "sofa_172", "cadeira_172", "estrela_172", "versao_172"):
    h = importlib.import_module(modulo).aplicar(h); print('ok', modulo, flush=True)
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
