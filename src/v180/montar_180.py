"""Monta a 1.8.0 por cima do arquivo único da 1.7.2.
uso: python montar_180.py --sobre 1.7.2_arquivo_unico.html saida.html
Depois: python ../computador_120/empacotar.py saida.html 1.8.0 <pasta das builds>"""
import importlib, os, sys
aqui = os.path.dirname(os.path.abspath(__file__))
for i, p in enumerate((aqui, os.path.join(aqui, "..", "v171"), os.path.join(aqui, '..', 'v170'), os.path.join(aqui, '..', 'v160'), os.path.join(aqui, '..', 'v141'), os.path.join(aqui, '..', 'proxima_versao'))): sys.path.insert(i, p)
VERSAO = os.environ['HC_VERSAO'] = '1.8.0'
import hcmod; hcmod.BRUTO = True
assert sys.argv[1] == '--sobre'
src, dst = sys.argv[2:4]
h = open(src, encoding='latin-1').read()
for modulo in ("versao_180", "banco_180", "jogador_180"):
    h = importlib.import_module(modulo).aplicar(h); print('ok', modulo, flush=True)
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
