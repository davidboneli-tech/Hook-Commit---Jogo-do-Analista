import sys;sys.path.insert(0,'.')
from cena import *
# sofa.py porta nome filtro : pessoa vai ao sofá; fotos de sentar, beber, levantar
liga();n,tipo=A[1],A[2];H=O+".hcOffice";V=H+".vida";js(V+'.max(0)');andar(int(A[3]),*([float(x) for x in A[4:6]] or []));js(H+".focoJogador()")
ok=js(V+".sair('%s','%s')"%(n,tipo));print(n,tipo,ok);L=[];t0=time.time();u=0;ult=None
while time.time()-t0<32:
  e=js("(()=>{const e="+V+".estado().find(x=>x.nome==='%s');return e?{p:e.passo,c:e.clip||'',a:e.anchor,f:e.andar,l:e.lugar}:null})()"%n)
  if not e:break
  if L and e['p']=='andar':folha(L[:24],'v/sofa_%s.jpg'%n.replace(' ',''),8);break
  k=(e['p'],e['c'])
  if k!=ult:print(round(time.time()-t0,1),k);ult=k;u=0;n0=time.time()
  if e['p'] in('assentar','acao') and e['f']==int(A[3]):
    js(V+".vel(1)")
    if not L:time.sleep(.2)
    if time.time()-u>(.45 if e['p']=='assentar' else .9) and (e['p']=='assentar' or time.time()-n0<8):L.append((f"{e['p']} {e['c']} {time.time()-n0:.1f}",recorte(e['a']['x'],.7,e['a']['z'],300,300)));u=time.time()
    if e['p']=='acao' and time.time()-n0>8:js(V+".vel(8)")
  else:js(V+".vel(4)")
  time.sleep(.05)
js(V+".vel(1)")
if L:folha(L[:24],'v/sofa_%s.jpg'%n.replace(' ',''),8)
print(len(L))
