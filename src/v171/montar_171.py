"""Monta a 1.7.1 por cima do arquivo único da 1.7.0.
uso: python montar_171.py --sobre 1.7.0_arquivo_unico.html saida.html
Depois: python ../computador_120/empacotar.py saida.html 1.7.1 <pasta das builds>"""
import importlib, os, sys
aqui = os.path.dirname(os.path.abspath(__file__))
for i, p in enumerate((aqui, os.path.join(aqui, '..', 'v170'), os.path.join(aqui, '..', 'v160'), os.path.join(aqui, '..', 'v141'), os.path.join(aqui, '..', 'proxima_versao'))): sys.path.insert(i, p)
import hcmod; hcmod.BRUTO = True
assert sys.argv[1] == '--sobre'
src, dst = sys.argv[2:4]
h = open(src, encoding='latin-1').read()
for modulo in ('cenario_171', 'movimentos_171', 'jogador_171', 'abertura_171', 'conteudo_171'):
    h = importlib.import_module(modulo).aplicar(h); print('ok', modulo, flush=True)
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
