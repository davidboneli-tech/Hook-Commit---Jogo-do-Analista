import json,os,sys
import numpy as np
from lista import L
E='G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/13_editor_publicacao/editor_animacao/'
P={p['id']:p for p in json.load(open('personagens.json',encoding='utf-8'))['personagens']}
JG={'caio':'apoio1','bianca':'apoio2','camila':'recepcionista','lucia':'secretaria','lourdes':'diarista'}
def jogo_id(i):return P[i].get('jogoId') or JG.get(i,i)
def faz(i):
    f=f'p/{i}/modelo.json'
    if not os.path.exists(f):f=E+f
    A=json.load(open(f))['geometries'][0]['data']['attributes'];t=np.array(A['uv']['array'],'f8').reshape(-1,2);pos=np.array(A['position']['array']).reshape(-1,3)
    g=np.array(json.load(open(f'jogo/{jogo_id(i)}/model.json',encoding='utf-8'))['uv'],'f8').reshape(-1,2)
    for flip in (0,1):
        u=t.copy()
        if flip:u[:,1]=1-u[:,1]
        # busca por celula
        K=1000;d={}
        for n,(a,b) in enumerate(np.floor(u*K).astype(int).tolist()):d.setdefault((a,b),[]).append(n)
        idx=np.zeros(len(g),int);er=np.full(len(g),9.)
        for n,(a,b) in enumerate(np.floor(g*K).astype(int).tolist()):
            c=[x for da in(-1,0,1) for db in(-1,0,1) for x in d.get((a+da,b+db),())]
            if c:e=((u[c]-g[n])**2).sum(1);k=e.argmin();idx[n]=c[k];er[n]=e[k]**.5
        if (er<1.5e-3).mean()>.9:break
    json.dump(idx.tolist(),open(f'mapa/{i}.json','w'));return i,jogo_id(i),len(t),len(g),flip,round(float((er<1e-3).mean()),5),float(er.max())
if __name__=='__main__':
    k,de=map(int,sys.argv[1:3])
    for i in list(L)[k::de]:print(*faz(i),flush=True)
