from cena import *
# perto.py porta nome tipo clipe t1,t2,.. alturas: fotos de perto no instante do movimento
liga();n,tipo,cl=A[1],A[2],A[3];ts=[float(x) for x in A[4].split(',')];H=O+".hcOffice";V=H+".vida";g=gente()[n];js(V+".max(0)");js(H+".reset()")
if js(H+".floor()")!=g['floor']:andar(g['floor'])
print(js(V+".sair('%s','%s')"%(n,tipo)));js(V+".vel(6)");L=[];t0=time.time();ini=None
Q="(()=>{const e="+V+".estado().find(x=>x.nome==='%s');return e?{p:e.passo,c:e.clip,a:e.anchor}:null})()"%n
while time.time()-t0<48 and ts:
  e=js(Q)
  if not e:break
  if e.get('c')==cl and e['p']=='acao':
    if ini is None:js(V+".vel(1)");ini=time.time()
    js(H+".locate('%s')"%n)
    if time.time()-ini>=ts[0]:
      p=e['a'];L.append((f"{time.time()-ini:.1f}",recorte(p['x'],.85,p['z'],300,400)));ts=[x for x in ts if x>time.time()-ini]
  time.sleep(.05)
js(V+".vel(1)");print(len(L),round(time.time()-t0));
if L:folha(L,'v/perto_%s.jpg'%n.replace(' ',''),5)
