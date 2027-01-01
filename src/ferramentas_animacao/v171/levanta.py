from cena import *
# levanta.py porta nome tipo [passo a fotografar: levantar|acao|sentar] [max s]
liga();n,tipo=A[1],A[2];fase=A[3] if len(A)>3 else 'levantar';lim=float(A[4]) if len(A)>4 else 45
H=O+".hcOffice";V=H+".vida";g=gente()[n];js(V+".max(0)");js(H+".reset()")
if js(H+".floor()")!=g['floor']:andar(g['floor'])
js(H+".locate('%s')"%n);time.sleep(1.3);ok=js(V+".sair('%s','%s')"%(n,tipo));print(n,tipo,ok)
L=[];t0=time.time();ult=None;viu=0
while ok is True and time.time()-t0<lim:
  e=js("(()=>{const e="+V+".estado().find(x=>x.nome==='%s');return e?{p:e.passo,c:e.clip,a:e.anchor,f:e.andar}:null})()"%n)
  if not e:break
  if e['p']!=ult:ult=e['p'];print(round(time.time()-t0,1),e['p'],e.get('c'),flush=True)
  if fase!='levantar' and e['p']!=fase:
    js(V+".vel(5)")
    if viu:break
  else:js(V+".vel(1)")
  if e['p']==fase:
    viu=1;p=e['a'] if fase=='acao' else g['p'];js(H+".locate('%s')"%n) if fase=='acao' else None
    if fase=='acao' and not L:time.sleep(.5)
    L.append((f"{time.time()-t0:.1f} {e.get('c')}",recorte(p['x'],(.9 if fase=='acao' else .65),p['z'],250,330)))
  elif viu:break
  time.sleep(.05 if fase!='acao' else .15)
js(V+".vel(1)")
if L:
  p=max(1,len(L)//18);folha(L[::p][:21],f'v/{fase}_{n.replace(" ","")}.jpg',7)
print(len(L))
