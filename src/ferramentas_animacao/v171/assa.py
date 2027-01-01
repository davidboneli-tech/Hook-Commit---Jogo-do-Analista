import drv,json,sys,time,os
from lista import L
porta,k,de=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);so=sys.argv[4:]
d=drv.liga(porta);d.vai('http://127.0.0.1:8878/assa.html');d.ate('window.PRONTO')
ids=so or [i for i in L][k::de]
for i in ids:
    t=time.time();falta=[x for x in L[i] if not os.path.exists(f'bk/{i}__{x[0]}.json')]
    if falta:print(i,round(time.time()-t),d.js('(async()=>JSON.stringify(await assa('+json.dumps(i)+','+json.dumps(falta)+')))()'),round(time.time()-t),'s',flush=True)
