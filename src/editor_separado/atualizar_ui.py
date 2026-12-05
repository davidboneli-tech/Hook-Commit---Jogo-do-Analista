"""Atualiza só a interface (CSS e JS do editor) numa pasta já montada por montar_editor.py, sem refazer tudo (minutos → segundos).
uso: python atualizar_ui.py pasta   (ex.: 13_editor_publicacao)
Mudanças no motor do jogo (vida_motor.py, trocas do montar_editor.py) precisam da montagem completa."""
import sys, os, re
pasta = sys.argv[1]
aqui = os.path.dirname(os.path.abspath(__file__))
ler = lambda n: open(os.path.join(aqui, n), encoding='utf-8').read()
js = ler('editor_ui.js')
for n in ['editor_equipe.js', 'editor_vida.js', 'editor_som.js', 'editor_luz.js', 'editor_prontos.js', 'editor_painel.js', 'editor_juntar.js', 'editor_claude.js']:
    js += chr(10) + ler(n)
js = 'window.__hceNomes=' + ler('nomes_snake_tabela.json').replace('</', '<\\/') + ';' + chr(10) + js
css = ler('editor_ui.css')
p = os.path.join(pasta, 'index.html')
h = open(p, encoding='utf-8').read()
import json
i = h.index('const SOM={'); j = h.index('}', h.index('dados:{', i) + 7)
chaves = dict(re.findall(r'(\w+):\(hcDado\("([0-9a-f]+)"\)\)', h[i:j + 2]))
js = 'window.__hceSomChaves=' + json.dumps(chaves) + ';' + chr(10) + js
a = h.index('<style id="hce-css">\n') + len('<style id="hce-css">\n'); b = h.index('\n</style>', a)
h = h[:a] + css + h[b:]
a = h.index('<script id="hce-js">\n') + len('<script id="hce-js">\n'); b = h.index('\n</script>', a)
h = h[:a] + js + h[b:]
open(p, 'w', encoding='utf-8', newline='').write(h)
print('interface atualizada em', p)
