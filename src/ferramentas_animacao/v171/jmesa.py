from cena import *
liga();H=O+'.hcOffice'
if js(O+'.hcTest.state().state')!='work':clicar('Minha mesa');espera(O+'.hcTest.state().state==="work"',20)
time.sleep(3);print(js('JSON.stringify('+O+'.hcTest.state())'));L=[]
for i in range(2):L.append((str(i),recorte(11.3,.8,1.5,560,420)));time.sleep(1.2)
folha(L,'v/j_mesa_%s.jpg'%A[1],2);print(ev("[...document.querySelectorAll('.hcc-janela,[class*=janela]')].length"))
