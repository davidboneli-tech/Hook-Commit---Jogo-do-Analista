"""Editor de animação, versão 22 (modo diretor), feita por cima da v21. Uso: py -X utf8 v22_diretor.py <index v21> <saída>"""
import sys, pathlib
A = pathlib.Path(__file__).parent
OFICIAL = len(sys.argv) > 3 and sys.argv[3] == 'oficial'  # oficial: o editor instalado do David; sem isso, sai a página de teste
h = open(sys.argv[1], encoding='utf-8').read()
le = lambda n: (A / n).read_text(encoding='utf-8')
def troca(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:90]); h = h.replace(a, b)
troca('<title>Editor de animação</title>', '<title>Editor de animação' + ('' if OFICIAL else ' · teste') + '</title>\n<meta name="claude:search" content="Editor de animação 3D em modo diretor, em português. Mostra uma pessoa num escritório fazendo um movimento, avisa o que está estranho, arruma sozinho e mostra o antes e o depois. Também dá para clicar no corpo ou pedir por escrito.">')
troca('<span class="selo">versão 21</span>', ('<span class="selo">versão 25</span>' if OFICIAL else '<span class="selo teste">TESTE · versão 22</span>') + '<button class="bt verde peq" id="bt-diretor">Voltar ao modo diretor</button>')
troca('</style>\n\n<div id="carregando">', le('diretor.css') + '</style>\n\n<div id="carregando">')
troca('<div class="aviso" id="aviso"></div>', le('diretor.html') + '<div class="aviso" id="aviso"></div>')
troca('<div class="vista" id="palco">', '<div class="vista" id="palco"><div id="d-anel" hidden></div>')
troca(' let yChao = 0;\n', ' let yChao = pisoCena(); // o chão é o da animação, com ou sem o móvel na tela\n')
troca("[L + 'HandIndex3', 0.3]]", "[L + 'HandIndex3', 0.3], ...['Middle', 'Ring', 'Pinky'].flatMap(d => [[L + 'Hand' + d + '1', 0.4], [L + 'Hand' + d + '2', 0.3], [L + 'Hand' + d + '3', 0.3]])]") # há modelos com os quatro dedos separados (Roberto)
troca("b.scale.clone()]); }", "b.scale.clone()]); }\n for (const P of Object.values(PARTES)) if (P.membro === 'dedos') P.ossos = P.ossos.filter(([o]) => ossoPor[o]);")
troca('window.EDT = { assar,', le('diretor.js') + '\nwindow.EDT = { ...window.EDT, assar,')
troca(" ec(); depoisDeMudar(); botaoTocar();\n}", " ec(); depoisDeMudar(); botaoTocar(); dirAbriu();\n}")
troca(' if (rotulo) aviso(rotulo, 1400);\n}', ' if (rotulo) aviso(rotulo, 1400);\n dirAgenda();\n}')
troca("function botaoTocar() {", "function botaoTocar() { $('#d-ico').setAttribute('d', tocando ? 'M6 4h4v16H6zM14 4h4v16h-4z' : 'M7 4l13 8-13 8z');")
troca(' if (atrRodando) return;\n', ' if (atrRodando || dirOn()) return;\n')
troca(" if (melhor) { if (modoSeq)", " if (dirOn()) { dirClicou(melhor, ev); return; }\n if (melhor) { if (modoSeq)")
troca("(document.body.classList.contains('m-poses') || modoSeq)) pegaParte", "(document.body.classList.contains('m-poses') || modoSeq || dirOn())) pegaParte")
troca(' atualizaMarcas(); seguraCelular(); posicionaMao();\n', " if (dirOn() && dur()) { const b = $('#d-barra'); if (document.activeElement !== b || tocando) b.value = Math.min(tVisto(), dur()) / dur() * 1000; }\n if (dirQuadro()) { requestAnimationFrame(quadro); return; }\n marcas.visible = !dirOn();\n atualizaMarcas(); seguraCelular(); posicionaMao(); dirAnel();\n")
# dados: o teste guarda em outra coleção e começa com uma cópia do que está salvo no editor oficial
troca("DOC = 'animacoes/' + PERS.id; salvoJson", "DOC = '" + ('animacoes/' if OFICIAL else 'diretor/') + "' + PERS.id; document.body.classList.add('diretor'); dirMenus(); duas = false; palco2.hidden = true; $('#vistas').classList.add('uma'); salvoJson")
troca("function salvar() {", "function salvar() {")
if not OFICIAL:
  troca("if (!db) { $('#bt-salvar').title = 'Salvar funciona quando o editor é aberto pelo claude.ai com a sua conta'; return; }\n try {\n  const s = await db.doc(DOC).get();",
      "if (!db) $('#bt-salvar').title = 'Salvar funciona quando o editor é aberto pelo claude.ai com a sua conta';\n try {\n  let s = db ? await db.doc(DOC).get() : { exists: false };\n  if (!s.exists) { const r = await fetch('p/' + PERS.id + '/salvo_oficial.json'); if (r.ok) { const d0 = await r.json(); s = { exists: true, data: () => d0 }; } }")
troca("if (n) aviso('📂 O que você salvou foi aberto', 2400);", "")
troca("const n = converte(s, c.duration); if (n) aviso(", "const n = converte(s, c.duration); if (n && !dirOn()) aviso(")
troca("if (n) aviso('◆ Suas correções antigas", "if (n && !dirOn()) aviso('◆ Suas correções antigas")
# movimentos pequenos de cada pessoa vêm juntos em p/<id>/pequenos.json (menos arquivos, abre mais rápido); os grandes continuam soltos
troca("await baixaJson(a.arq, '')", "await baixaClipe(a.arq)")
troca('window.EDT = { ...window.EDT, assar,', "const pacotes = {}; async function baixaClipe(arq) { const m = arq.match(/^p\\/([^/]+)\\/clipes\\/(.+)\\.json$/), x = m && PERS_TODOS.find(q => q.id === m[1]); if (x && x.pequenos) { pacotes[m[1]] ||= baixaJson('p/' + m[1] + '/pequenos.json', '').catch(e => { delete pacotes[m[1]]; throw e; }); const P = await pacotes[m[1]]; if (P[m[2]]) return P[m[2]]; } return baixaJson(arq, ''); }\nwindow.EDT = { ...window.EDT, assar,")
h = h if h.lstrip().lower().startswith('<!doctype') else '<!DOCTYPE html>\n<meta charset="utf-8">\n' + h
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(h)
print('ok', len(h))
