from cena import *
liga();G=gente();js(O+".hcOffice.vida.max(0)");js(O+".hcOffice.reset()")
for f in (0,1):
  andar(f);L=[]
  for n,g in G.items():
    if g['floor']!=f or n=='Diarista':continue
    js(O+".hcOffice.locate('%s')"%n);time.sleep(1.6)
    for k in range(1):L.append((n,recorte(g['p']['x'],.65,g['p']['z'])));time.sleep(.9)
  folha(L,f'v/mesas{f}.jpg',4)
print('ok')
