# jobj.py porta regexNome saida t1,t2.. [altura] : o jogador clica no objeto e faz a ação
from cena import *
import re
liga();H=O+'.hcOffice';js(H+'.vida.max(0)')
if js(O+'.hcTest.state().state')=='work':clicar('Levantar');espera(O+'.hcTest.state().state==="floor"',15)
clicar('Aéreo');time.sleep(2.5)
P=[p for p in js('JSON.stringify('+H+'.pieces().map(p=>({n:p.name,x:p.x,y:p.y,z:p.z})))') if re.search(A[1],p['n'] or '',re.I)];print(P[:4])
p=P[0];y=float(A[4]) if len(A)>4 else 1.
q=js("(()=>{const t="+H+".tela(%s,%s,%s),r="%(p['x'],y,p['z'])+O+".querySelector('canvas').getBoundingClientRect();return [r.x+t.x*r.width,r.y+t.y*r.height]})()")
cmd('Input.dispatchMouseEvent',{'type':'mouseMoved','x':q[0],'y':q[1]});time.sleep(.5);print(q,js('JSON.stringify('+O+'.hcAura?.alvoEm?.(%s,%s)||null)'%tuple(js('(()=>{const r='+O+'.querySelector("canvas").getBoundingClientRect();return [(%s-r.x)/r.width,(%s-r.y)/r.height]})()'%(q[0],q[1])))))
for ty in('mousePressed','mouseReleased'):cmd('Input.dispatchMouseEvent',{'type':ty,'x':q[0],'y':q[1],'button':'left','clickCount':1})
time.sleep(.6);print(js('JSON.stringify([...document.querySelectorAll("[class*=toast],[role=status],[role=alert]")].map(e=>e.innerText).filter(Boolean).slice(0,5))'),js(H+'.player()'))
ts=[float(x) for x in A[3].split(',')];L=[];t0=time.time();ini=None
S="(()=>{const a=globalThis.__hcJogAcao,b=globalThis.__hcJogBeber,p="+H+".player().pos;return {a:a?a.clip:b?'beber':null,v:a?!!a.virou:!!b,x:p.x,z:p.z,path:"+O+".hcTest.state().path.length}})()"
while time.time()-t0<45 and ts:
  e=js(S)
  if e['a'] and not e['path']:
    if ini is None:ini=time.time();print(e);js(H+'.focoJogador()')
    if time.time()-ini>=ts[0]:L.append((f"{e['a']} {time.time()-ini:.1f}",recorte(e['x'],.85,e['z'],300,400)));ts=[x for x in ts if x>time.time()-ini]
  elif ini:break
  time.sleep(.05)
print(len(L),round(time.time()-t0),js(S));
if L:folha(L,'v/jobj_%s.jpg'%A[2],6)
