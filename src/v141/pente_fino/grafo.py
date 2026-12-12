"""Código morto transitivo: função que só é chamada por funções mortas também está morta."""
import re, glob, os, bisect
exec(open('mortas.py', encoding='utf-8').read().split('allt =')[0])   # F, JS, defs
spans = []   # (ini, fim, nome, arquivo)


def fim_corpo(v, pos):
    i = v.find('{', pos)
    if i < 0 or i - pos > 400:
        e = v.find(';', pos); return e if e > 0 else pos
    d = 0; j = i
    while j < len(v):
        c = v[j]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: break
        j += 1
    return j


por_arq = {}
for n, k, pos in defs:
    if len(n) <= 2: continue
    por_arq.setdefault(k, []).append((pos, fim_corpo(JS[k], pos), n))
nomes = {}
for k, L in por_arq.items():
    for a, b, n in L: nomes.setdefault(n, []).append((k, a, b))
# nomes definidos mais de uma vez: ambíguos, tratar como vivos (anotar)
ambig = {n for n, L in nomes.items() if len(L) > 1}
refs = {n: set() for n in nomes}   # n -> conjunto de chamadores ('*' = topo)
rx = re.compile(r'[A-Za-z_$][\w$]*')
for k, v in F.items():
    L = sorted(por_arq.get(k, []))
    for m in rx.finditer(v):
        n = m.group(0)
        if n not in refs: continue
        p = m.start()
        # chamador = def mais interna que contém p
        dono = None
        for a, b, nn in L:
            if a <= p <= b and (dono is None or a >= dono[0]): dono = (a, b, nn)
        if dono and dono[2] == n and dono[0] <= p < dono[0] + 200 and p - dono[0] < 60 + len(n):
            continue   # a própria definição
        refs[n].add(dono[2] if dono else '*')
vivo = {n for n, r in refs.items() if '*' in r or n in ambig}
mud = True
while mud:
    mud = False
    for n, r in refs.items():
        if n not in vivo and any(c in vivo and c != n for c in r):
            vivo.add(n); mud = True
mortos = [(sum(b - a for k, a, b in nomes[n]), n, nomes[n][0][0], JS[nomes[n][0][0]].count('\n', 0, nomes[n][0][1]) + 1, sorted(refs[n])) for n in refs if n not in vivo]
mortos.sort(reverse=True)
print('mortos', len(mortos), 'bytes', sum(m[0] for m in mortos))
for m in mortos: print('%6d %-32s %s:%d  chamado_por=%s' % (m[0], m[1], m[2], m[3], ','.join(m[4])[:120]))
