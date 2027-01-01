set -eo pipefail; export PYTHONUTF8=1; PY="C:/Users/USUARIO/AppData/Local/Python/bin/python.exe"; S="C:/Users/USUARIO/AppData/Local/Temp/claude/s/290219978955/scratchpad"
F="G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte"; cd "$F/v171"
[ "$1" = div ] || "$PY" montar_171.py --sobre "C:/Users/USUARIO/Documents/Hook_Commit_Jogo_analista/_base_montagem/base_1.7.0_arquivo_unico.html" "$S/hc171_unico.html"
cd ../computador_120; "$PY" publico.py "$S/hc171_unico.html" "$S/hc171_pub.html"; "$PY" dividir.py "$S/hc171_pub.html" "$S/pub171"; "$PY" enxugar.py "$S/pub171"; rm -f "$S/hc171_pub.html"; echo FIM
