import re, glob, collections, os, sys
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 1
F = {os.path.basename(fn)[:-3]: open(fn, encoding='utf-8').read() for fn in glob.glob('corpus/*.js')}
fh = open('hc/fora.txt', encoding='utf-8').read()
F['fora_html'] = re.sub(r'<(script|style)([^>]*)>(.*?)</\1>', '', fh, flags=re.S)
del fh
JS = {k: v for k, v in F.items() if not (k.startswith('est') and 'style' in k) and k != 'est__html'}
ID = r'([A-Za-z_$][\w$]*)'
pat = re.compile(
    r'(?:\bfunction\s*\*?\s*' + ID + r'\s*\()'
    r'|(?:\b(?:const|let|var)\s+' + ID + r'\s*=\s*(?:async\s*)?(?:function\b|\(|[A-Za-z_$][\w$]*\s*=>))'
    r'|(?:[,;]\s*' + ID + r'\s*=\s*(?:async\s*)?(?:function\b|\([^()]*\)\s*=>))')
defs = []
for k, v in JS.items():
    if k in ('mod00_m1', 'fora__b1829', 'estacao0_m0'):
        continue
    for m in pat.finditer(v):
        n = m.group(1) or m.group(2) or m.group(3)
        defs.append((n, k, m.start()))
allt = '\n'.join(F.values())
cnt = collections.Counter(re.findall(r'[A-Za-z_$][\w$]*', allt))


def corpo(v, pos):
    i = v.find('{', pos)
    if i < 0 or i - pos > 400:
        e = v.find(';', pos); return (e - pos) if e > 0 else 0
    d = 0; j = i
    while j < len(v):
        c = v[j]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: break
        j += 1
    return j - pos


dead = []
seen = set()
for n, k, pos in defs:
    if len(n) <= 2 or (n, k) in seen: continue
    seen.add((n, k))
    if cnt[n] <= LIM:
        dead.append((corpo(JS[k], pos), n, k, JS[k].count('\n', 0, pos) + 1, cnt[n]))
dead.sort(reverse=True)
print('defs', len(defs), 'candidatas', len(dead), 'bytes', sum(d[0] for d in dead))
for d in dead: print('%6d  %-34s %s:%d  refs=%d' % d)
