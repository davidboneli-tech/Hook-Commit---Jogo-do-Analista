import numpy as np,json,sys
S=sys.argv[1]; meta=json.load(open(S+'/game_'+sys.argv[3]+'/model.json',encoding='utf-8'))
guv=np.array(meta['uv']).reshape(-1,2)
d=np.fromfile(S+'/uv_'+sys.argv[2]+'.bin',dtype=np.dtype([('v','<i4'),('u','<f4'),('w','<f4')]))
buv=np.stack([d['u'],d['w']],1)
for flip in (False,True):
    t=buv.copy()
    if flip: t[:,1]=1-t[:,1]
    best=np.empty(len(guv)); idx=np.empty(len(guv),int)
    for i in range(0,len(guv),500):
        D=((guv[i:i+500,None]-t[None])**2).sum(-1); idx[i:i+500]=D.argmin(1); best[i:i+500]=np.sqrt(D.min(1))
    print('flip',flip,'uv dist mean',best.mean(),'p99',np.percentile(best,99),'max',best.max(),'exact(<1e-3)',(best<1e-3).mean())
    if flip or best.mean()<1e-3: np.save(S+'/uvmap_'+sys.argv[2]+'_%d.npy'%flip,d['v'][idx])
