"""1.4.0 · Painel BI: destrava no pleno (ícone e janela), gráficos com os dados do banco hookcommit, mini-tour da Renata
e o aviso "Seu presente de pleno". uso: python patch_bi.py entrada.html saida.html   (bi.css e bi.js na mesma pasta)"""
import sys, re, base64, os
src, dst = sys.argv[1:3]
aqui = os.path.dirname(os.path.abspath(__file__))
ler = lambda n: open(os.path.join(aqui, n), encoding='utf-8').read()
h = open(src, encoding='utf-8').read()
m = re.search(r'(<script type="application/octet-stream" id="hcd-pagina-estacao_de_trabalho">)([^<]*)(</script>)', h)
assert m, 'estação não encontrada'
est = base64.b64decode(m.group(2)).decode('utf-8')
assert 'hc-bi140' not in est, 'essa build já tem o Painel BI'
def troca(a, b):
    global est
    assert est.count(a) == 1, (a[:60], est.count(a))
    est = est.replace(a, b)
troca("window.HC_APPS=HC_APPS;", "window.HC_APPS=HC_APPS;window.HC_BANCO=BANCO;")
troca("if(t==='pleno'){aviso('O Painel BI abre quando você chegar a analista pleno.');return;}",
      "if(t==='pleno'&&!window.hcEhPleno?.()){aviso('O Painel BI abre quando você chegar a analista pleno.');return;}")
bloco = '<style id="hc-bi140">\n' + ler('bi.css') + '\n</style>\n<script id="hc-bi140-js">\n' + ler('bi.js').replace('</script', '<\\/script') + '\n</script>\n'
i = est.rfind('</body>'); assert i > 0
est = est[:i] + bloco + est[i:]
h = h[:m.start(2)] + base64.b64encode(est.encode('utf-8')).decode() + h[m.end(2):]
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h))
