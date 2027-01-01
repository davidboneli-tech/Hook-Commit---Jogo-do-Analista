import json,gzip,os
import numpy as np
AN='G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte/v171/anim/'
for clip in ('celular_pe','drink_pe','xerox','procurar','maquina','fala','walk','typing','sit','rise'):
    R=[]
    for d in sorted(os.listdir(AN)):
        f=AN+d+'/'+clip+'.json'
        if not os.path.exists(f):continue
        m=json.load(open(f));b=np.frombuffer(gzip.decompress(open(f[:-5]+'.bin.gz','rb').read()),'<i2').reshape(m['count'],-1,3).astype(np.int32)
        v=np.cumsum(b,0)*m['step'];q=v[len(v)//2];h=q[:,1].max();s=q[:,1]>h*.45
        R.append((d,round(float(np.median(q[s,0])),2),round(float(np.median(q[s,2])),2),round(float(q[:,1].min()),2)))
    L=[r for r in R if abs(r[1])>.1 or abs(r[2])>.14];print(clip,len(R),'fora:',L if clip not in('sit','rise','typing') else len(L))
