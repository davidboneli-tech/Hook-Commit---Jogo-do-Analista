"""Cópia de teste de uma build dividida (index.html + dados/) com o contador.js no começo do index.html.
Os dados viram links (hard link), sem copiar 300 MB. A build original não é tocada.
uso: python preparar.py PASTA_BUILD PASTA_COPIA"""
import sys, os, shutil
src, dst = sys.argv[1], sys.argv[2]
AQUI = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(dst): shutil.rmtree(dst)
for raiz, _, arqs in os.walk(src):
    rel = os.path.relpath(raiz, src); os.makedirs(os.path.join(dst, rel), exist_ok=True)
    for a in arqs:
        if rel == '.' and a == 'index.html': continue
        os.link(os.path.join(raiz, a), os.path.join(dst, rel, a))
h = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
i = h.index('<head>') + 6
h = h[:i] + '<script>' + open(os.path.join(AQUI, 'contador.js'), encoding='utf-8').read() + '</script>' + h[i:]
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(h)
print('ok', dst)
