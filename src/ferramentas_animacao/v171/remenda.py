"""leva para pub171 (já dividida) só as diferenças entre o ensaio anterior (seco_ant.html) e o novo (seco.html), no código do motor"""
import difflib,glob,json,sys
A=open('seco_ant.html','rb').read().decode('utf-8','replace');B=open('seco.html','rb').read().decode('utf-8')
a=A.splitlines(True);b=B.splitlines(True)
R=[]
for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if len(a)<4000 else []:
    if t!='equal' and '\ufffd' not in ''.join(aa[i1:i2]):R.append((''.join(a[i1:i2]),''.join(b[j1:j2]),''.join(a[i1-1:i1]),))
if len(a)>=4000:
    # alinhamento simples: linhas comuns no começo e no fim, e difflib só no meio
    p=0
    while a[p]==b[p]:p+=1
    q=0
    while a[-1-q]==b[-1-q]:q+=1
    aa,bb=a[p:len(a)-q],b[p:len(b)-q];print('meio',len(aa),len(bb))
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,aa,bb,autojunk=False).get_opcodes():
        if t!='equal' and '\ufffd' not in ''.join(aa[i1:i2]):R.append((''.join(aa[i1:i2]),''.join(bb[j1:j2]),''.join(aa[i1-1:i1])))
F={f:open(f,encoding='utf-8',newline='').read() for f in glob.glob('../pub171/dados/b*.js')+['../pub171/index.html']}
formas=[lambda s:s,lambda s:json.dumps(s,ensure_ascii=False)[1:-1],lambda s:json.dumps(s,ensure_ascii=False)[1:-1].replace('</','<\\/'),lambda s:json.dumps(s)[1:-1],lambda s:s.replace('\\','\\\\').replace('`','\\`').replace('${','\\${')]
muda=set()
for x,y,ant in R:
    if not x:x,y=ant,ant+y
    ok=0
    for f in F:
        for g in formas:
            if F[f].count(g(x))==1:F[f]=F[f].replace(g(x),g(y));ok=1;muda.add(f);break
        if ok:break
    print('ok' if ok else 'NÃO ACHEI',len(x),len(y),x[:70].strip())
for f in muda:open(f,'w',encoding='utf-8',newline='').write(F[f]);print(f)
