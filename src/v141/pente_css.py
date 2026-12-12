"""Pente fino, etapa 5 (A4 + A5): limpeza do CSS das duas páginas (jogo e computador), feita por regra, não à mão.

A4  regra morta: TODAS as partes do seletor citam uma classe ou id que não aparece em lugar nenhum do jogo
    (código, HTML, CSS montado pelo código, blocos de dados). Classes montadas no código ('hcd-'+x, `hc-${x}`)
    contam como usadas pelo prefixo. O que estiver dentro de :not(...), :is(...) ou [...] não conta.
A5  declaração sobrescrita: a mesma propriedade, no MESMO seletor, é declarada de novo mais adiante numa regra
    POSTERIOR da mesma página (fora de @media), e a de baixo ganha (mesma ou maior importância). Pelas regras do
    CSS, a de cima nunca vale. Só sai quando todas as partes do seletor estão cobertas. Fallbacks dentro da mesma
    regra (height:100vh;height:100dvh) ficam. Propriedades com prefixo (-webkit-...) e variáveis (--x) ficam.
Nada dentro de @media/@supports/@keyframes é mexido, nem estilos montados pelo código (só <style> da página).
Nenhum código do jogo apaga ou desliga <style> (conferido em 11/12/2026); por isso a ordem das folhas não muda."""
import re, base64, gzip, zlib

_SCRIPT_OU_STYLE = re.compile(r'<script\b[^>]*>.*?</script>|<style\b([^>]*)>(.*?)</style>', re.S)
_ESTACAO = re.compile(r'(id="hcd-pagina-estacao_de_trabalho">)([A-Za-z0-9+/=]+)(<)')
_B64JS = re.compile(r'''data:text/javascript;base64,([A-Za-z0-9+/=]+)''')
_DADO = re.compile(r'<script type="application/octet-stream" id="hcd-[^"]*">([A-Za-z0-9+/=]*)</script>')
_PALAVRA = re.compile(r'[A-Za-z_][\w-]*')


# ---------- palavras usadas no jogo ----------
def _js_recursivo(t, saida):
    saida.append(_B64JS.sub('', t))
    for m in _B64JS.finditer(t):
        try:
            _js_recursivo(base64.b64decode(m.group(1)).decode('utf-8', 'replace'), saida)
        except Exception:
            pass


def _texto_dado(b):
    try:
        d = base64.b64decode(b)
    except Exception:
        return ''
    if d[:2] == b'\x1f\x8b':
        try: d = gzip.decompress(d)
        except Exception: return ''
    try:
        t = d.decode('utf-8')
    except UnicodeDecodeError:
        try: t = zlib.decompress(d, -15).decode('utf-8')
        except Exception: return ''
    return t if '\x00' not in t[:2000] else ''


_PECA = re.compile(r'<script\b([^>]*)>(.*?)</script>|<style\b[^>]*>.*?</style>', re.S)
_DIN = re.compile(r"""['"`]([a-z][\w-]*-)['"`]?\s*\+|['"`]([a-z][\w-]*-)\$\{""")


def palavras_usadas(fora, pc):
    """fora: página de fora (texto, pode ser latin-1); pc: página do computador. Devolve (palavras, prefixos dinâmicos).
    Lê pedaço por pedaço (sem copiar a página inteira): HTML, scripts (com os módulos de dentro) e blocos de dados."""
    palavras, din = set(), set()

    def junta(t):
        t = re.sub(r'[A-Za-z0-9+/=]{3000,}', '', t)
        palavras.update(_PALAVRA.findall(t))
        for a, b in _DIN.findall(t):
            din.add(a or b)

    for pagina in (fora, pc):
        pos = 0
        for m in _PECA.finditer(pagina):
            junta(pagina[pos:m.start()]); pos = m.end()
            if m.group(1) is None:
                continue                                  # <style> da página: não conta como uso
            if 'application/octet-stream' in m.group(1):
                if len(m.group(2)) < 40_000_000:
                    junta(_texto_dado(m.group(2)))        # bloco de dados (missões, manual...)
                continue
            pedacos = []
            _js_recursivo(m.group(2), pedacos)
            for p in pedacos:
                junta(p)
            src = re.search(r'src="data:text/javascript;base64,([A-Za-z0-9+/=]+)"', m.group(1))
            if src:
                pedacos = []
                _js_recursivo(base64.b64decode(src.group(1)).decode('utf-8', 'replace'), pedacos)
                for p in pedacos:
                    junta(p)
        junta(pagina[pos:])
    return palavras, din


# ---------- leitura do CSS ----------
def _itens(css):
    """divide o CSS de cima em itens: ('regra', ini, fim, seletor, ini_corpo, fim_corpo) ou ('outro', ini, fim)"""
    i, n, itens = 0, len(css), []
    while i < n:
        c = css[i]
        if c.isspace():
            i += 1; continue
        if css.startswith('/*', i):
            j = css.find('*/', i + 2); j = n if j < 0 else j + 2
            itens.append(('outro', i, j)); i = j; continue
        # acha o próximo { ou ; no nível de cima (respeitando aspas, comentários e parênteses)
        j, par, q = i, 0, None
        while j < n:
            d = css[j]
            if q:
                if d == '\\': j += 2; continue
                if d == q: q = None
            elif css.startswith('/*', j):
                k = css.find('*/', j + 2); j = n if k < 0 else k + 2; continue
            elif d in '"\'': q = d
            elif d == '(': par += 1
            elif d == ')': par -= 1
            elif par == 0 and d in '{;}': break
            j += 1
        if j >= n:
            itens.append(('outro', i, n)); break
        if css[j] == ';' or css[j] == '}':
            itens.append(('outro', i, j + 1)); i = j + 1; continue
        # bloco: acha o } que fecha
        k, prof, q = j + 1, 1, None
        while k < n and prof:
            d = css[k]
            if q:
                if d == '\\': k += 2; continue
                if d == q: q = None
            elif css.startswith('/*', k):
                e = css.find('*/', k + 2); k = n if e < 0 else e + 2; continue
            elif d in '"\'': q = d
            elif d == '{': prof += 1
            elif d == '}': prof -= 1
            k += 1
        sel = css[i:j].strip()
        if sel.startswith('@') or prof:
            itens.append(('outro', i, k))
        else:
            itens.append(('regra', i, k, sel, j + 1, k - 1))
        i = k
    return itens


def _declaracoes(corpo):
    """[(ini, fim, prop, important)] das declarações do corpo de uma regra"""
    out, i, n = [], 0, len(corpo)
    while i < n:
        j, par, q = i, 0, None
        while j < n:
            d = corpo[j]
            if q:
                if d == '\\': j += 2; continue
                if d == q: q = None
            elif d in '"\'': q = d
            elif d == '(': par += 1
            elif d == ')': par -= 1
            elif d == ';' and par == 0: break
            j += 1
        dec = corpo[i:j]
        if ':' in dec and not dec.strip().startswith('/*'):
            p, v = dec.split(':', 1)
            p = p.strip().lower()
            imp = bool(re.search(r'!\s*important\s*$', v.strip(), re.I))
            out.append((i, min(j + 1, n), p, imp))
        i = j + 1
    return out


def _partes(sel):
    sel = re.sub(r'/\*.*?\*/', '', sel, flags=re.S)
    partes, prof, ini = [], 0, 0
    for k, c in enumerate(sel):
        if c in '([': prof += 1
        elif c in ')]': prof -= 1
        elif c == ',' and prof == 0:
            partes.append(sel[ini:k]); ini = k + 1
    partes.append(sel[ini:])
    return [re.sub(r'\s+', ' ', p.strip()) for p in partes if p.strip()]


def _sem_parenteses(s):
    for _ in range(4):
        s = re.sub(r'\([^()]*\)|\[[^\[\]]*\]', '', s)
    return s


def _parte_morta(p, palavras, din):
    nomes = re.findall(r'[.#](-?[A-Za-z_][\w-]*)', _sem_parenteses(p))
    for c in nomes:
        if c not in palavras and not any(c.startswith(x) for x in din):
            return True
    return False


# ---------- limpeza de uma página ----------
def limpar_pagina(pagina, palavras, din, conta):
    """devolve a página com o CSS limpo; conta = dict de estatísticas"""
    estilos = [m for m in _SCRIPT_OU_STYLE.finditer(pagina) if m.group(1) is not None]
    # 1) todas as regras de cima, em ordem
    regras = []   # (n_estilo, item, partes, decls)
    por_estilo = []
    for e, m in enumerate(estilos):
        css = m.group(2)
        its = _itens(css)
        por_estilo.append(its)
        for it in its:
            if it[0] == 'regra':
                regras.append((e, it, _partes(it[3]), _declaracoes(css[it[4]:it[5]])))
    # 2) A5: para cada (parte, prop), a última posição e se ela é !important; vem de trás para frente
    tirar = {}   # (e, ini_regra) -> set(índices de declaração)
    vistos = {}  # (parte, prop) -> (tem_important_depois, tem_normal_depois)
    for (e, it, partes, decls) in reversed(regras):
        css = estilos[e].group(2)
        cobertas = []
        for di, (a, b, p, imp) in enumerate(decls):
            if p.startswith('-'):
                continue
            ok = bool(partes)
            for s in partes:
                v = vistos.get((s, p))
                if not v or not (v[0] or (not imp and v[1])):
                    ok = False; break
            if ok:
                cobertas.append(di)
        if cobertas:
            tirar[(e, it[1])] = set(cobertas)
        for (a, b, p, imp) in decls:   # esta regra passa a contar para as de cima
            for s in partes:
                v = vistos.get((s, p), (False, False))
                vistos[(s, p)] = (v[0] or imp, v[1] or not imp)
    # 3) reescreve cada <style>
    novos = []
    for e, m in enumerate(estilos):
        css, its, out, pos = m.group(2), por_estilo[e], [], 0
        for it in its:
            if it[0] != 'regra':
                continue
            ini, fim, sel = it[1], it[2], it[3]
            partes = _partes(sel)
            if partes and all(_parte_morta(p, palavras, din) for p in partes):
                out.append(css[pos:ini]); pos = fim
                conta['regras_mortas'] += 1; conta['bytes'] += fim - ini
                continue
            fora = tirar.get((e, ini))
            if fora:
                corpo = css[it[4]:it[5]]
                decls = _declaracoes(corpo)
                resto = ''.join(corpo[a:b] for di, (a, b, p, imp) in enumerate(decls) if di not in fora)
                # mantém o que não é declaração (comentários soltos) só se houver
                if not resto.strip().strip(';').strip():
                    out.append(css[pos:ini]); pos = fim
                    conta['regras_vazias'] += 1; conta['bytes'] += fim - ini
                else:
                    resto = resto.rstrip()
                    if resto.endswith(';') and not corpo.rstrip().endswith(';'):
                        resto = resto[:-1]
                    novo = css[ini:it[4]] + resto + '}'
                    out.append(css[pos:ini]); out.append(novo); pos = fim
                    conta['bytes'] += (fim - ini) - len(novo)
                conta['decl_sobrescritas'] += len(fora)
        out.append(css[pos:])
        novos.append(''.join(out))
    # 4) remonta a página
    partes, pos = [], 0
    for m, novo in zip(estilos, novos):
        partes.append(pagina[pos:m.start(2)]); partes.append(novo); pos = m.end(2)
    partes.append(pagina[pos:])
    return ''.join(partes), [(m.group(2), n) for m, n in zip(estilos, novos) if m.group(2) != n]


def limpar(h, bruto=True, trocas=None):
    """aplica A4 + A5 nas duas páginas da build h (lida em latin-1 quando bruto). Devolve (h, contas).
    trocas: lista onde guardar (página, original, novo) de cada <style> alterado (para o teste lado a lado)."""
    m = _ESTACAO.search(h)
    pc = base64.b64decode(m.group(2)).decode('utf-8')
    palavras, din = palavras_usadas(h, pc)   # nomes de classe são ASCII: dá para ler o texto bruto direto
    contas = {}
    c = contas['computador'] = {'regras_mortas': 0, 'regras_vazias': 0, 'decl_sobrescritas': 0, 'bytes': 0}
    pc2, tr = limpar_pagina(pc, palavras, din, c)
    if trocas is not None: trocas += [('pc', a, b) for a, b in tr]
    h = h[:m.start(2)] + base64.b64encode(pc2.encode('utf-8')).decode() + h[m.end(2):]
    c = contas['jogo'] = {'regras_mortas': 0, 'regras_vazias': 0, 'decl_sobrescritas': 0, 'bytes': 0}
    h, tr = limpar_pagina(h, palavras, din, c)
    if trocas is not None:
        dec = (lambda s: s.encode('latin-1').decode('utf-8')) if bruto else (lambda s: s)
        trocas += [('fora', dec(a), dec(b)) for a, b in tr]
    return h, contas
