from cena import *
liga();H=O+'.hcOffice';andar(0,8.6,4.2);js(H+'.focoJogador()');time.sleep(2);L=[]
for tipo in('Bebedouro','Cafeteira'):
  p=js('JSON.stringify('+H+'.player().pos)');print(p)
  js("(()=>{globalThis.__hcJogBeber={x:%s,z:%s,ang:.55,t0:-1,tipo:'%s'};return 1})()"%(p['x'],p['z'],tipo));time.sleep(1.2);t0=time.time()
  for t in(.5,1.8,2.6,3.6,4.6):
    time.sleep(max(0,t-(time.time()-t0)));L.append((tipo+' %.1f'%(time.time()-t0),recorte(p['x'],1.1,p['z'],300,330)))
  time.sleep(6)
folha(L,'v/bebef_%s.jpg'%A[1],5)
