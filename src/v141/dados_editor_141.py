"""1.4.1: troca na build os dados do editor que a 1.4.0 já trazia pelos salvos depois (pasta de copia_para_dados.py).
uso como módulo (build lida como latin-1, hcmod.BRUTO): h = dados_editor_141.aplicar(h, pasta)
Troca: cenário (HC_LAYOUT_PADRAO + revisão nova), bloco hc-editor140-dados (extras, vida, sons),
hc-maos140 (objeto na mão) e hc-glb140 (.glb importados)."""
import json, os, re, zlib
from hcmod import bruto


def _ler(pasta, nome, padrao=None):
    f = os.path.join(pasta, nome)
    return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else padrao


def _js(d):
    return bruto(json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))


def _bloco(h, ident, novo):
    a = '<script type="application/json" id="%s">' % ident
    assert h.count(a) == 1, (ident, h.count(a))
    i = h.index(a) + len(a); j = h.index('</script>', i)
    return h[:i] + novo + h[j:]


def aplicar(h, pasta):
    lay = _ler(pasta, 'layout.json')
    assert lay, 'pasta sem layout.json'
    k = 'const HC_LAYOUT_PADRAO='
    assert h.count(k) == 1
    j0 = h.index(k) + len(k)
    _, fim = json.JSONDecoder().raw_decode(h, j0)
    h = h[:j0] + _js(lay) + h[fim:]
    rev = 'layout-david-20261207' + '%010d' % zlib.crc32(json.dumps(lay, sort_keys=True).encode())
    h, n = re.subn(r"revision='layout-david-\d+'", "revision='" + rev + "'", h, count=1)
    assert n == 1, 'revisão do layout não encontrada'
    print('revisão do cenário:', rev)
    h = _bloco(h, 'hc-editor140-dados', _js({'extras': _ler(pasta, 'extras.json', {}) or {}, 'vida': _ler(pasta, 'vida.json'),
                                             'sons': _ler(pasta, 'sons.json', {}) or {}}))
    maos = _ler(pasta, 'maos.json')
    if maos is not None:   # mesmo filtro do maos_140: só clipes com objeto
        maos = {n: {c: v for c, v in (d or {}).items() if v and v.get('objeto')} for n, d in maos.items()}
        h = _bloco(h, 'hc-maos140', _js({n: d for n, d in maos.items() if d}))
    glb = _ler(pasta, 'glb.json')
    if glb:
        h = _bloco(h, 'hc-glb140', _js(glb))
    return h
