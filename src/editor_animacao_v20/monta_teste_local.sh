#!/bin/sh
# Monta a página de teste (13_editor_publicacao/editor_animacao_teste/index.html) e a cópia local com banco simulado.
R="G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista"
S="$1"
py -I -X utf8 "$R/11_codigo_fonte/editor_animacao/parte8/v20_patch.py" "$R/11_codigo_fonte/editor_animacao/parte8/base_v19_index.html" "$R/13_editor_publicacao/editor_animacao_teste/index.html" teste || exit 1
[ -n "$S" ] && py -I -X utf8 - "$S" "$R" <<'PY'
import sys
S,R=sys.argv[1],sys.argv[2]
t=open(S+'/v19.html',encoding='utf-8').read()
fake=t[t.index('<script>'):t.index('<script type="importmap">')]
h=open(R+'/13_editor_publicacao/editor_animacao_teste/index.html',encoding='utf-8').read()
i=h.index('<script type="importmap">')
open(S+'/index.html','w',encoding='utf-8').write('<meta charset="utf-8">'+h[:i]+fake+h[i:])
print('local ok')
PY
