"""1.7.1: quanto cada jogador sobe e recua na cadeira para as mãos ficarem em cima do tampo (75 cm) e no teclado."""
import json,gzip,os,numpy as np
AN='G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte/v171/anim/';R={}
for g in sorted(os.listdir(AN)):
    if not g.startswith('player'):continue
    M=json.load(open(f'jogo/{g}/model.json',encoding='utf-8'));c=M['clips']['idle'];b=np.fromfile(f'jogo/{g}/{os.path.basename(c["file"])[:-3]}','<i2').astype(np.int32).reshape(c['count'],-1);I=((np.cumsum(b,0) if c.get('encoding')=='delta' else b)*c['step']).reshape(c['count'],-1,3)[0]
    f=AN+g+'/typing.json';m=json.load(open(f));b=np.frombuffer(gzip.decompress(open(f[:-5]+'.bin.gz','rb').read()),'<i2').reshape(m['count'],-1).astype(np.int32);v=(np.cumsum(b,0)*m['step']).reshape(m['count'],-1,3)
    h=np.array(c['hands'][:3]);o=[];
    for s in(1,-1):
        p=h*[s,1,1];vm=v.mean(0);k=(np.linalg.norm(I-p,axis=1)<.1)&(abs(I[:,0])>abs(p[0])-.035)&(np.sign(I[:,0])==np.sign(p[0]))&(vm[:,2]>.27)&(np.linalg.norm(vm-np.median(vm[(np.linalg.norm(I-p,axis=1)<.1)&(abs(I[:,0])>abs(p[0]))&(np.sign(I[:,0])==np.sign(p[0]))],0),axis=1)<.12);q=v[:,k]
        o.append((int(k.sum()),q.mean((0,1)).round(2).tolist(),round(float(np.median(np.percentile(q[...,1],8,axis=1))),3),round(float(np.median(np.percentile(q[...,2],95,axis=1))),3)))
    falta=max(.757-min(a[2] for a in o),-.03);sobe=float(np.clip(falta,-.03,.15));z=max(a[3] for a in o);recua=float(np.clip(z-.58,-.03,.09));R[g[7:]]=round(sobe,3);print(g,o,R[g[7:]],'' if falta<=.15 else 'PEDE %.2f'%falta)
json.dump(R,open('ajuste_jog.json','w'));print(json.dumps(R))
