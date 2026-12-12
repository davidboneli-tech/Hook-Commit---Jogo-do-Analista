"""CSS morto: regras cujas classes não aparecem em nenhum JS nem HTML."""
import re, glob, os, collections
F = {os.path.basename(fn)[:-3]: open(fn, encoding='utf-8').read() for fn in glob.glob('corpus/*.js')}
fh = open('hc/fora.txt', encoding='utf-8').read()
F['fora_html'] = re.sub(r'<(script|style)([^>]*)>(.*?)</\1>', '', fh, flags=re.S); del fh
CSS = {k: v for k, v in F.items() if 'style' in k and k.startswith('est')}
for k in ['fora__b%d' % i for i in (1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841, 1842, 1843, 1846, 1850, 1852, 1855, 1856, 1858, 1859, 1861, 1863, 1865, 1866, 1867, 1869, )]:
    if k in F: CSS[k] = F[k]
NAO_CSS = {k: v for k, v in F.items() if k not in CSS}
codigo = '\n'.join(NAO_CSS.values())
# tirar CSS embutido em strings do JS conta como uso? não: procurar classes no código sem os blocos de <style> dentro de strings é difícil;
# contamos só ocorrências fora de seletores: palavra que aparece após class=, className, classList, querySelector, ou em string.
palavras = collections.Counter(re.findall(r'[A-Za-z_][\w-]*', codigo))
# prefixos usados em montagem dinâmica de classe ('hcd-'+x, `hc-${x}`)
din = set(re.findall(r"""['"`]([a-z][\w-]*-)['"`]?\s*\+|['"`]([a-z][\w-]*-)\$\{""", codigo))
din = {a or b for a, b in din}
tot = 0; mortos = []
for k, v in CSS.items():
    v2 = re.sub(r'/\*.*?\*/', '', v, flags=re.S)
    # regras simples (não entra em @media aninhado com precisão, mas serve de estimativa)
    for m in re.finditer(r'([^{}@]+)\{([^{}]*)\}', v2):
        sel = m.group(1).strip()
        if not sel or sel.startswith(('from', 'to')) or re.fullmatch(r'[\d.%,\s]+', sel): continue
        partes = [s.strip() for s in sel.split(',')]
        vivas = []
        for s in partes:
            cls = re.findall(r'\.([A-Za-z_][\w-]*)', s)
            ids = re.findall(r'#([A-Za-z_][\w-]*)', s)
            ok = True
            for c in cls + ids:
                if palavras[c] == 0 and not any(c.startswith(p) for p in din):
                    ok = False; break
            vivas.append(ok)
        if not any(vivas):
            mortos.append((len(m.group(0)), k, sel[:110]))
mortos.sort(key=lambda x: (x[1], -x[0]))
porarq = collections.defaultdict(int)
for n, k, s in mortos: porarq[k] += n
tamarq = {k: len(v) for k, v in CSS.items()}
print('regras mortas', len(mortos), 'bytes', sum(x[0] for x in mortos))
for k in sorted(porarq, key=lambda k: -porarq[k]): print('%-34s %7d de %7d B' % (k, porarq[k], tamarq[k]))
print('prefixos dinâmicos', sorted(din)[:80])
with open('css.out', 'w', encoding='utf-8') as f:
    for n, k, s in mortos: f.write('%5d %-30s %s\n' % (n, k, s))
