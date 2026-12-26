"""Monta a 1.7.0 por cima do arquivo único da 1.6.0.
uso: python montar_170.py --sobre 1.6.0_arquivo_unico.html saida.html
Depois: python ../computador_120/empacotar.py saida.html 1.7.0 <pasta das builds>"""
import importlib, os, sys
aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, aqui); sys.path.insert(1, os.path.join(aqui, '..', 'v141')); sys.path.insert(2, os.path.join(aqui, '..', 'proxima_versao'))
import hcmod; hcmod.BRUTO = True
assert sys.argv[1] == '--sobre'
src, dst = sys.argv[2:4]
h = open(src, encoding='latin-1').read()
for modulo in ('cenario_170', 'falas_170', 'email_170', 'travas_170', 'telas_170', 'conteudo_170', 'banco_atacado', 'som_170', 'jogador_170', 'mesa_170', 'caminhada_170', 'memoria_170'):
    h = importlib.import_module(modulo).aplicar(h); print('ok', modulo, flush=True)
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', dst, len(h))
