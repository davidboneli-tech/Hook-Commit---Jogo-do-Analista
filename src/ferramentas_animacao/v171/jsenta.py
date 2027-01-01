from cena import *
liga();H=O+'.hcOffice';js(H+'.vida.max(0)');js(H+'.reset()')
def filme(estados,nome,lim=14,fim=None):
  L=[];t=time.time()
  while time.time()-t<lim:
    e=js('JSON.stringify('+O+'.hcTest.state())')
    if e['state'] in estados:L.append((f"{time.time()-t:.1f} {e['state']}",recorte(11.35,.7,1.3,300,300)))
    if e['state']==fim:L.append((fim,recorte(11.35,.7,1.3,300,300)));break
    time.sleep(.04)
  p=max(1,len(L)//13);folha(L[::p][:14]+L[-1:],nome,5);print(nome,len(L),L[-1][0] if L else None)
js(H+'.focoJogador()')
clicar('Minha mesa');js("setTimeout(()=>0,1)")
filme(('approach','sit','scoot','pull'),'v/j_senta.jpg',25,'work')
time.sleep(1.5);clicar('Levantar');filme(('back','rise','restore'),'v/j_levanta.jpg',10,'floor')
