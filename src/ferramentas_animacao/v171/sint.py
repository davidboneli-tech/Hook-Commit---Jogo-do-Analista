import glob,json
from drv import liga
d=liga(9340);d.vai('about:blank')
for f in sorted(glob.glob('sx/*.mjs')):
    c=open(f,encoding='utf-8').read()
    # compila como módulo sem executar: um import inexistente no início impede a execução
    e="(async()=>{const u=URL.createObjectURL(new Blob(["+json.dumps("import 'hc-nao-existe';\n"+c)+"],{type:'text/javascript'}));try{await import(u);return 'executou?'}catch(x){return x.name+': '+x.message}})()"
    r=str(d.js(e))
    if 'hc-nao-existe' not in r:print(f,len(c),r[:300])
print('fim')
