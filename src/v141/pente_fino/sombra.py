"""CSS sobrescrito: mesma regra (seletor + propriedade) redefinida mais adiante na mesma página, fora de @media.
A declaração anterior nunca vale (a não ser que a anterior tenha !important e a nova não)."""
import re, glob, os, collections
def pag(arqs):
    decl = []   # (ordem, arquivo, seletor, prop, important, tamanho)
    o = 0
    for k in arqs:
        v = open('corpus/%s.js' % k, encoding='utf-8').read()
        v = re.sub(r'/\*.*?\*/', '', v, flags=re.S)
        # tira blocos @media/@supports/@keyframes inteiros (aproximação)
        v = re.sub(r'@(media|supports|keyframes|-webkit-keyframes|font-face)[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}', '', v)
        for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', v):
            sels = [re.sub(r'\s+', ' ', s.strip()) for s in m.group(1).split(',') if s.strip()]
            for d in m.group(2).split(';'):
                if ':' not in d: continue
                p, val = d.split(':', 1); p = p.strip().lower()
                if not p or p.startswith('--'): continue
                imp = '!important' in val
                for s in sels:
                    decl.append((o, k, s, p, imp, len(s) // max(1, len(sels)) + len(d) + 1)); o += 1
    ult = {}
    for d in decl: ult.setdefault((d[2], d[3]), []).append(d)
    som = collections.defaultdict(int); n = collections.defaultdict(int); tot = collections.defaultdict(int)
    for d in decl: tot[d[1]] += d[5]
    for key, L in ult.items():
        for i, d in enumerate(L[:-1]):
            depois = L[i + 1:]
            if any(e[4] or not d[4] for e in depois):
                som[d[1]] += d[5]; n[d[1]] += 1
    return som, n, tot
EST = sorted(k[:-3] for k in map(os.path.basename, glob.glob('corpus/est__*style*.js')))
FORA = ['fora__b%d' % i for i in (1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841, 1842, 1843, 1846, 1850, 1852, 1855, 1856, 1858, 1859, 1861, 1863, 1865, 1866, 1867, 1869)]
for nome, arqs in (('computador', EST), ('jogo', FORA)):
    som, n, tot = pag(arqs)
    print('==', nome, 'declarações sobrescritas', sum(n.values()), '≈', sum(som.values()) // 1024, 'KB de', sum(tot.values()) // 1024, 'KB')
    for k in arqs:
        if som[k]: print('   %-32s %6d B (%d decl) de %6d B' % (k, som[k], n[k], tot[k]))
