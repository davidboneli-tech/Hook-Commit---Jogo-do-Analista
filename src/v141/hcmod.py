"""Ajudante da 1.4.1: troca trechos de código dentro da build arquivo único, onde quer que estejam.
O jogo guarda o código em camadas: <script type="module" src="data:...base64">, módulos dentro de módulos
(import ... from "data:text/javascript;base64,..."), a página do computador (id="hcd-pagina-estacao_de_trabalho")
e scripts comuns. trocar() acha a camada mais funda que contém o trecho, troca e recodifica de dentro para fora.
Cada troca confere quantas vezes o trecho aparece e para se não bater."""
import re, base64

# [1.4.1] Modo bruto: a build tem emoji solto fora das camadas, e aí o Python guarda o texto com 4 bytes por letra
# (1,4 GB por cópia; faltava memória). Lida como latin-1, cada byte do arquivo vira uma letra (344 MB por cópia).
# Nesse modo o que entra direto no texto de fora (scripts comuns) passa por bruto(); as camadas base64 não mudam.
BRUTO = False


def bruto(s):
    return s.encode('utf-8').decode('latin-1') if BRUTO else s

_ANINHADO = re.compile(r'"data:text/javascript;base64,([A-Za-z0-9+/=]+)"')
_MODULO = re.compile(r'(<script type="module" src="data:text/javascript;base64,)([A-Za-z0-9+/=]+)(")')
_ESTACAO = re.compile(r'(id="hcd-pagina-estacao_de_trabalho">)([A-Za-z0-9+/=]+)(<)')


def _dec(b):
    return base64.b64decode(b).decode('utf-8')


def _enc(t):
    return base64.b64encode(t.encode('utf-8')).decode()


def _sem_aninhados(t):
    return _ANINHADO.sub('""', t)


def _proc(t, fn, achou):
    """aplica fn na camada mais funda de t que contém o trecho; devolve o texto novo"""
    partes, i = [], 0
    for m in _ANINHADO.finditer(t):
        dentro = _dec(m.group(1))
        novo = _proc(dentro, fn, achou)
        if novo is not dentro:
            partes.append(t[i:m.start(1)]); partes.append(_enc(novo)); i = m.end(1)
    if partes:
        partes.append(t[i:]); t2 = ''.join(partes)
    else:
        t2 = t
    r = fn(t2, _sem_aninhados(t2))
    if r is not None:
        achou.append(1); return r
    return t2 if partes else t


def trocar(h, a, b, nome, n=1):
    """troca o trecho a por b (n vezes) na camada certa da build h"""
    achou = []

    def faz(a, b):
        def fn(t, visivel):
            c = visivel.count(a)
            if not c: return None
            assert c == n, (nome, c, a[:100])
            return t.replace(a, b)
        return fn
    return _em_tudo(h, faz(a, b), achou, nome, faz(bruto(a), bruto(b)))


def editar(h, marca, fn_texto, nome):
    """chama fn_texto(texto) na camada que contém a marca (uma vez)"""
    achou = []

    def fn(t, visivel):
        if marca not in visivel: return None
        return fn_texto(t)
    return _em_tudo(h, fn, achou, nome)


def _em_tudo(h, fn, achou, nome, fn_fora=None):
    # 1. módulos <script type="module" src=data:>
    partes, i = [], 0
    for rx in (_MODULO, _ESTACAO):
        for m in rx.finditer(h):
            dentro = _dec(m.group(2))
            antes = len(achou)
            novo = _proc(dentro, fn, achou)
            if len(achou) > antes:
                h = ''.join((h[:m.start(2)], _enc(novo), h[m.end(2):]))
                assert len(achou) == 1, (nome, 'apareceu em mais de um lugar')
                return h
    # 2. scripts comuns (texto puro na página)
    r = (fn_fora or fn)(h, h)
    assert r is not None, (nome, 'trecho não encontrado')
    return r


def ler(h, marca):
    """devolve o texto da camada que contém a marca (para conferir)"""
    out = []
    editar(h, marca, lambda t: (out.append(t), t)[1], 'ler')
    return out[0]
