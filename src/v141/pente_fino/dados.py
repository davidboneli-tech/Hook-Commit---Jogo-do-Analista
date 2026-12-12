"""Blocos de dados (hcd-*) da build: tamanho, repetidos (mesmo conteúdo) e sem ninguém que os leia."""
import re, sys, hashlib, glob, os, collections
src = sys.argv[1]
h = open(src, encoding='latin-1').read()
blocos = {}
for m in re.finditer(r'<script type="([^"]+)" id="(hcd-[^"]+)">', h):
    ini = m.end(); fim = h.find('</script>', ini)
    corpo = h[ini:fim]
    blocos[m.group(2)] = (m.group(1), len(corpo), hashlib.md5(corpo.encode('latin-1')).hexdigest())
# camada da estação (tem id hcd-pagina-...) é código, não dado
print('blocos hcd', len(blocos), sum(b[1] for b in blocos.values()) // 2**20, 'MB')
# todo o texto decodificado (camadas completas, sem truncar)
txt = []
for fn in glob.glob('hc/*.txt') + glob.glob('hc/fora/*.txt'):
    if os.path.basename(fn).startswith('fora.') : continue
    txt.append(open(fn, encoding='utf-8').read())
txt.append(open('hc/fora.txt', encoding='utf-8').read())
T = '\n'.join(txt)
usados = collections.Counter()
for bid in blocos:
    curto = bid[4:]
    usados[bid] = T.count(curto) - T.count('id="%s"' % bid)   # tira a própria declaração
# repetidos
por_hash = collections.defaultdict(list)
for bid, (tp, n, hs) in blocos.items(): por_hash[hs].append(bid)
rep = [(blocos[L[0]][1] * (len(L) - 1), L) for L in por_hash.values() if len(L) > 1]
rep.sort(reverse=True)
print('repetidos: grupos', len(rep), 'desperdício', sum(r[0] for r in rep) // 1024, 'KB')
for w, L in rep[:25]: print('  %7d KB  x%d  %s' % (w // 1024, len(L), ' '.join(L[:4])))
sem = sorted(((blocos[b][1], b, blocos[b][0]) for b in blocos if usados[b] <= 0), reverse=True)
print('sem referência:', len(sem), sum(s[0] for s in sem) // 1024, 'KB')
for n, b, tp in sem[:40]: print('  %7d KB  %s  %s' % (n // 1024, b, tp))
# maiores
print('maiores:')
for bid, (tp, n, hs) in sorted(blocos.items(), key=lambda x: -x[1][1])[:15]: print('  %7d KB %s %s refs=%d' % (n // 1024, bid, tp, usados[bid]))
