# 1.7.2: pessoa no tamanho certo -> as mãos continuam no mesmo ponto da mesa (o quadril sobe/avança o que o braço encolheu)
import json,numpy as np
from conv import Pessoa,POSTO
A=json.load(open('ajuste.json',encoding='utf-8'));B={};E={}
for i,n in POSTO.items():
    s=Pessoa(i);E[i]=round(s.esc,4);x=s.bk('typing');y,z=A[n]
    if x:
        b,j=x;H=np.array(j['H']).mean(0);d=((H[6:9]+H[9:12])/2-H[:3])*(s.esc-1);y+=d[1];z-=d[2]
    B[n]=[round(float(y),3),round(float(z),3)]
    print(i,E[i],A[n],B[n],flush=True)
json.dump(B,open('ajuste.json.novo','w',encoding='utf-8'),ensure_ascii=False)
