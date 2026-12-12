"""Desmonta as camadas de código da build arquivo único em arquivos separados (só leitura)."""
import re, base64, sys, os, json
src, out = sys.argv[1], sys.argv[2]
h = open(src, encoding='latin-1').read()
print('total', len(h))
ANI = re.compile(r"""["']data:text/javascript;base64,([A-Za-z0-9+/=]+)["']""")
MOD = re.compile(r'<script type="module" src="data:text/javascript;base64,([A-Za-z0-9+/=]+)"')
EST = re.compile(r'id="hcd-pagina-estacao_de_trabalho">([A-Za-z0-9+/=]+)<')
BIG = re.compile(r'[A-Za-z0-9+/=]{20000,}')
idx = []
def grava(nome, t, pai, tipo):
    # tira blobs grandes (dados) para o arquivo ficar só com código
    blobs = []
    def sub(m):
        blobs.append(len(m.group(0))); return '«BLOB%d %dKB»' % (len(blobs)-1, len(m.group(0))//1024)
    # aninhados primeiro
    filhos = []
    def subani(m):
        n = '%s_m%d' % (nome, len(filhos)); filhos.append(n)
        dentro = base64.b64decode(m.group(1)).decode('utf-8')
        grava(n, dentro, nome, 'aninhado')
        return '"«MOD %s»"' % n
    t2 = ANI.sub(subani, t)
    t3 = BIG.sub(sub, t2)
    open(os.path.join(out, nome + '.txt'), 'w', encoding='utf-8').write(t3)
    idx.append(dict(nome=nome, pai=pai, tipo=tipo, bytes=len(t.encode('utf-8')), codigo=len(t3.encode('utf-8')), blobs=sum(blobs), nblobs=len(blobs), filhos=filhos))
for i, m in enumerate(MOD.finditer(h)):
    grava('mod%02d' % i, base64.b64decode(m.group(1)).decode('utf-8'), '', 'module')
for i, m in enumerate(EST.finditer(h)):
    grava('estacao%d' % i, base64.b64decode(m.group(1)).decode('utf-8'), '', 'estacao')
# página de fora, sem os módulos
fora = MOD.sub('<script type="module" src="«MOD»"', h)
fora = EST.sub('id="hcd-pagina-estacao_de_trabalho">«ESTACAO»<', fora)
fora = fora.encode('latin-1').decode('utf-8', 'replace')
grava('fora', fora, '', 'pagina')
json.dump(idx, open(os.path.join(out, '_indice.json'), 'w'), indent=1)
for e in sorted(idx, key=lambda e: -e['codigo']):
    print('%-14s %-8s %9d KB tot %7d KB cod %7d KB blobs(%d) filhos=%d' % (e['nome'], e['tipo'], e['bytes']//1024, e['codigo']//1024, e['blobs']//1024, e['nblobs'], len(e['filhos'])))
