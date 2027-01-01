"""1.7.1: "procurar arquivo" dos colegas sem o avanço de ~62 cm (no editor ele encostava a pessoa no arquivo de lá; no jogo ela já para encostada).
Tronco fica a 12 cm para trás do ponto, mãos dentro da gaveta aberta. uso: python ajusta_arquivo.py [pasta pub para atualizar também]"""
import json,gzip,os,sys,glob,base64,numpy as np
AN='G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte/v171/anim/';ALVO=-.12
pub={}
for d in sorted(os.listdir(AN)):
    f=AN+d+'/procurar.json'
    if d.startswith('player') or not os.path.exists(f):continue
    m=json.load(open(f));B=f[:-5]+'.bin.gz';raw=open(B,'rb').read();b=np.frombuffer(gzip.decompress(raw),'<i2').reshape(m['count'],-1).astype(np.int32)
    v=(np.cumsum(b,0)*m['step']).reshape(m['count'],-1,3)
    h=v[0][:,1];s=(h>h.max()*.45)&(h<h.max()*.62);c=np.median(v[:,s],1);n=len(c);meio=np.median(c[n//5:n*4//5],0)
    if abs(meio[2]-ALVO)<.03:print(d,'já está');continue
    k=np.clip((c[:,2]-c[0,2])/(meio[2]-c[0,2]),0,1);w=np.minimum.reduce([np.ones(n),np.maximum.accumulate(k),np.maximum.accumulate(k[::-1])[::-1]]);w=w*w*(3-2*w)
    dx,dz=-meio[0]*w,(ALVO-meio[2])*w;v[:,:,0]+=dx[:,None];v[:,:,2]+=dz[:,None]
    q=np.round(v/m['step']).astype(np.int32).reshape(n,-1);e=q.copy();e[1:]-=q[:-1];novo=gzip.compress(e.astype('<i2').tobytes(),9);open(B,'wb').write(novo)
    for key in ('heads','hands'):
        a=np.array(m[key]).reshape(n,3);a[:,0]+=dx;a[:,2]+=dz;m[key]=[round(float(x),4) for x in a.reshape(-1)]
    if m.get('obj'):
        o=np.array(m['obj']['m']).reshape(-1,7);t=np.minimum(np.arange(len(o))+round(m['obj'].get('t0',0)*10),n-1);o[:,0]+=dx[t];o[:,2]+=dz[t];m['obj']['m']=[round(float(x),4) for x in o.reshape(-1)]
    json.dump(m,open(f,'w'));pub[base64.b64encode(raw).decode()]=base64.b64encode(novo).decode();print(d,'%.2f -> %.2f'%(meio[2],np.median(np.median(v[n//5:n*4//5][:,s],1)[:,2])),'obj' if m.get('obj') else '')
if len(sys.argv)>1:
    for f in glob.glob(sys.argv[1]+'/dados/npc/*.js'):
        t=open(f,encoding='utf-8').read()
        for a in pub:
            if a in t:open(f,'w',encoding='utf-8',newline='').write(t.replace(a,pub[a]));print('pub',os.path.basename(f));break
