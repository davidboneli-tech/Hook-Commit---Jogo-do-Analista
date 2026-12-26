"""Gera a build pública dividida e o zip para o itch.io.
uso: python empacotar.py build_unica_com_memoria.html X.Y.Z pasta_das_builds
Saída: <pasta>/hook_commit_X.Y.Z/hc_teste/hook_commit_X.Y.Z.html + dados/   e   <pasta>/hook_commit_X.Y.Z/hook_commit_X.Y.Z.zip (com index.html)"""
import sys, os, subprocess, zipfile, shutil
src, ver, base = sys.argv[1:4]
aqui = os.path.dirname(os.path.abspath(__file__))
pasta = os.path.join(base, 'hook_commit_' + ver); teste = os.path.join(pasta, 'hc_teste')
assert not os.path.exists(os.path.join(teste, 'hook_commit_%s.html' % ver)), 'essa versão já existe: não sobrescrever'
tmp = os.path.join(os.environ.get('TEMP', '.'), 'hc_publico_%s.html' % ver)
subprocess.check_call([sys.executable, os.path.join(aqui, 'publico.py'), src, tmp])
saida = os.path.join(os.environ.get('TEMP', '.'), 'hc_pub_' + ver)
subprocess.check_call([sys.executable, os.path.join(aqui, 'dividir.py'), tmp, saida])
if tuple(map(int, ver.split('.'))) >= (1, 7, 0): subprocess.check_call([sys.executable, os.path.join(aqui, 'enxugar.py'), saida])
os.makedirs(teste, exist_ok=True)
shutil.copytree(os.path.join(saida, 'dados'), os.path.join(teste, 'dados'))
shutil.copy2(os.path.join(saida, 'index.html'), os.path.join(teste, 'hook_commit_%s.html' % ver))
z = os.path.join(pasta, 'hook_commit_%s.zip' % ver)
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
    zf.write(os.path.join(saida, 'index.html'), 'index.html')
    for r, _, fs in os.walk(os.path.join(saida, 'dados')):
        for f in fs:
            p = os.path.join(r, f); zf.write(p, os.path.relpath(p, saida).replace('\\', '/'))
os.remove(tmp); shutil.rmtree(saida)
print('ok', pasta, 'zip', round(os.path.getsize(z) / 1e6), 'MB')
