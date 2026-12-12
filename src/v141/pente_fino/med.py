import re,glob,os
tot=0;com=0
for fn in glob.glob('corpus/*.js'):
    k=os.path.basename(fn)
    if k.startswith(('estacao0_m0','mod00_m1','fora__b1829','fora__b1844')): continue
    v=open(fn,encoding='utf-8').read(); tot+=len(v.encode())
    c=re.findall(r'/\*.*?\*/',v,re.S)+re.findall(r'(?m)^\s*//[^\n]*$',v)
    com+=sum(len(x.encode()) for x in c)
print('codigo',tot//1024,'KB comentarios',com//1024,'KB')
m=open('corpus/fora__b1845.js',encoding='utf-8').read().split('\n')
def soma(a,b): return sum(len(l.encode())+1 for l in m[a-1:b])
print('marcos sofa 370-417',soma(370,417),'sergio livro 419-470',soma(419,470),'cafe 1211-1298',soma(1211,1298))
