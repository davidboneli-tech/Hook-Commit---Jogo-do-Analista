"""Computador, partes 2 em diante, dentro da estação:
 - parte 2: editor de código estilo VS Code (editor.css + editor.js);
 - parte 3+: aplicativos novos com tela própria (apps_pc.css + apps_pc.js): Console SQL, ...;
 - destrava na área de trabalho (desk.js da 1.2.0, já embutido) os ícones que deixaram de ser "em breve".
Aplica numa build que já tem a parte 1 (hc-desk-v120). Pode rodar de novo: troca a versão anterior.
uso: python patch_pc2.py entrada.html saida.html"""
import sys, re, base64, os
src, dst = sys.argv[1:3]
aqui = os.path.dirname(os.path.abspath(__file__))
ler = lambda n: open(os.path.join(aqui, n), encoding='utf-8').read()
css = ler('editor.css') + '\n' + ler('apps_pc.css')
js = ler('editor.js') + '\n' + ler('apps_pc.js')
# ícones que já funcionam (o desk.js embutido na 1.2.0 ainda diz "em breve")
DESTRAVA = ["sql:['Console SQL','#336791','breve']"]
# ícone novo na área de trabalho: História (primeiro da lista, para quem acabou de chegar)
NOVOS = [("const ICONES=['tasks',", "const ICONES=['historia','tasks',"),
         ("home:['Início','#2a4059']};", "home:['Início','#2a4059'],historia:['História','#b5622b']};"),
         ("  home:'<path d=\"m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z\"/>'};",
          "  home:'<path d=\"m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z\"/>',\n  historia:'<path d=\"M6 3h11a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6z\"/><path d=\"M6 3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2M9 8h7M9 12h7M9 16h4\"/>'};")]
h = open(src, encoding='utf-8').read()
m = re.search(r'(<script type="application/octet-stream" id="hcd-pagina-estacao_de_trabalho">)([^<]*)(</script>)', h)
assert m, 'estação não encontrada'
est = base64.b64decode(m.group(2)).decode('utf-8')
assert 'hc-desk-v120' in est, 'falta a parte 1 do computador'
for d in DESTRAVA:
    if d in est:
        est = est.replace(d, d.replace(",'breve'", ''))
for a, b in NOVOS:
    if b not in est:
        assert est.count(a) == 1, ('desk.js mudou?', a[:50], est.count(a))
        est = est.replace(a, b)
est = re.sub(r'<style id="hc-pc2">.*?</style>\n<script id="hc-pc2-js">.*?</script>\n', '', est, flags=re.S)
bloco = '<style id="hc-pc2">\n' + css + '\n</style>\n<script id="hc-pc2-js">\n' + js.replace('</script', '<\\/script') + '\n</script>\n'
i = est.rfind('</body>'); assert i > 0
est = est[:i] + bloco + est[i:]
h = h[:m.start(2)] + base64.b64encode(est.encode('utf-8')).decode() + h[m.end(2):]
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h))
