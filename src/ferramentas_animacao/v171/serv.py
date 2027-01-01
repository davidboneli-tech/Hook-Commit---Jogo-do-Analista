from cena import *
liga();H=O+'.hcOffice';andar(1,13.2,12.2);js(H+'.focoJogador()');time.sleep(2)
al="{nome:'Servidor',pos:{x:%s,z:%s},tipo:'objeto'}"
P=[p for p in js('JSON.stringify('+H+'.pieces().map(p=>({n:p.name,x:p.x,z:p.z})))') if p['x']>12.3 and p['z']>12.3];print([(p['n'],round(p['x'],2),round(p['z'],2)) for p in P])
r=next(p for p in P if 'rack' in p['n'].lower() or 'servidor' in p['n'].lower());u=js('JSON.stringify('+H+'.pontoDe('+al%(r['x'],r['z'])+'))');print(r,u)
print(js('JSON.stringify('+H+'.free(13.72,14.264))'))
if u and 'x' in u:
  js(H+'.walkTo({x:%s,z:%s})'%(u['x'],u['z']));time.sleep(5);print(js('JSON.stringify('+H+'.player())'))
  js("(()=>{globalThis.__hcJogAcao={x:%s,z:%s,ang:%s,t0:-1,clip:'botao',vel:1};return 1})()"%(r['x'],r['z'],u['ang']));time.sleep(2);L=[('servidor',recorte(13.9,.9,13.9,520,460))]
  time.sleep(4);q=js("(()=>{const t="+H+".tela(14.75,1,13.9),r="+O+".querySelector('canvas').getBoundingClientRect();return [r.x+t.x*r.width,r.y+t.y*r.height]})()")
  for ty in('mouseMoved','mousePressed','mouseReleased'):cmd('Input.dispatchMouseEvent',{'type':ty,'x':q[0],'y':q[1],'button':'none' if ty=='mouseMoved' else 'left','clickCount':0 if ty=='mouseMoved' else 1});time.sleep(.15)
  time.sleep(5);shot('v/comp.jpg');folha(L,'v/serv.jpg',1)
