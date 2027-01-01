# funções para dirigir o jogo no Chrome de teste
import sys,json,time,base64,os
PORTA=sys.argv[1] if len(sys.argv)>1 and sys.argv[1].isdigit() else '9340'
sys.argv=['x','--port',PORTA]
sys.path.insert(0,r'G:\Meu Drive\02_projetos_e_aplicativos\jogo_do_analista\11_codigo_fonte\v141\medir_memoria')
import cdp,memoria
ws=None
def liga():
  global ws; ws=cdp.aba(); return ws
def ev(e): return cdp.avaliar(ws,e)
def js(e):
  r=ev(e)
  try: return json.loads(r)
  except Exception: return r
def shot(n):
  r=ws.call('Page.captureScreenshot',{'format':'jpeg','quality':85}); open(n,'wb').write(base64.b64decode(r['result']['data']))
def clica(x,y):
  for t in ('mouseMoved','mousePressed','mouseReleased'):
    ws.call('Input.dispatchMouseEvent',{'type':t,'x':x,'y':y,**({} if t=='mouseMoved' else {'button':'left','clickCount':1})})
def btn(rx): return ev("(()=>{const b=[...document.querySelectorAll('button,[role=button],a,div')].find(b=>b.offsetParent&&/^\\s*("+rx+")/.test(b.textContent)&&b.textContent.length<60);if(!b)return 'sem';b.click();return 'ok '+b.textContent.trim().slice(0,30)})()")
def espera(e,s=40):
  t=time.time()
  while time.time()-t<s:
    if js('!!('+e+')')is True: return True
    time.sleep(.4)
  return False
def abre(url,save=None):
  liga(); ws.call('Page.enable'); ws.call('Page.navigate',{'url':url}); time.sleep(1)
  if save:
    espera("document.readyState==='complete'",60); ev("(()=>{localStorage.clear();const s="+json.dumps(save)+";for(const k in s)localStorage.setItem(k,s[k]);return 1})()"); ws.call('Page.navigate',{'url':url}); time.sleep(1)
def entra():
  R=[espera("document.querySelector('.ab-tocar')",40)]; ev("document.querySelector('.ab-tocar').click()"); time.sleep(1.2)
  t=time.time();viu=0
  while time.time()-t<50:   # pula o vídeo e continua a partida
    ev("[...document.querySelectorAll('#hc-abertura button')].find(b=>/Pular/.test(b.textContent))?.click()")
    if js("!!document.querySelector('#hc-player-opening[open]')&&!document.getElementById('hc-abertura')") is True: viu=1; clicar('Continuar partida')
    if viu and js("!document.getElementById('hc-abertura')&&!document.querySelector('#hc-player-opening[open]')&&!!document.getElementById('hc-integrated')?.hcOffice?.player") is True: R.append(round(time.time()-t)); break
    time.sleep(1)
  time.sleep(6); return R
O="document.getElementById('hc-integrated')"
def mem(rot):
  ws.call('HeapProfiler.collectGarbage'); time.sleep(1)
  P=memoria.processos(); ab=max([p for p in P if p[0]=='renderer'],key=lambda p:p[2]); g=[p for p in P if p[0].lower()=='gpu'] or [('',0,0,0)]
  h=js("({h:performance.memory.usedJSHeapSize/1e6|0})"); print(rot,'| aba',ab[2],'MB | gpu',g[0][2],'MB | heap',h.get('h'),flush=True); return ab[2],g[0][2]

def cmd(m,p={}): return ws.call(m,p)

def clicar(rx):   # clique de verdade no botão visível
  r=js("(()=>{const b=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&/^\\s*("+rx+")/.test(b.textContent)).pop();if(!b)return null;b.scrollIntoView({block:'center'});const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,b.disabled]})()")
  if isinstance(r,list): time.sleep(.3); clica(r[0],r[1])
  return r

SEL="[...document.querySelectorAll('.hc-game-talk button,[class*=talk] button,[role=dialog] button,dialog[open] button')].filter(b=>b.offsetParent&&!b.disabled&&!/Voltar/.test(b.textContent))"
def conversa(seg=50,para=8):   # escolhe a primeira opção até a conversa acabar
  par=0;n=0;t0=time.time()
  while time.time()-t0<seg:
    r=js("(()=>{const d="+SEL+";const b=d[0];if(!b)return 0;const t=b.textContent.trim().slice(0,50);b.click();return t})()")
    if r==0:
      par+=1
      if par>para: return n
      time.sleep(.5); continue
    par=0;n+=1;time.sleep(.3)
  return n
CAMP=O+".__camp"

def det(rot):
  cmd('HeapProfiler.collectGarbage'); time.sleep(.5); memoria.dump('d.json')
  best=None
  for e in json.load(open('d.json')):
    if e.get('ph')!='v': continue
    A=e['args']['dumps'].get('allocators',{}); s=lambda k:int(A.get(k,{}).get('attrs',{}).get('size',{}).get('value','0'),16)/1e6
    t=s('partition_alloc')+s('v8')+s('malloc')
    if not best or t>best[0]: best=(t,{k.split('/',1)[-1]:round(s(k)) for k in ('partition_alloc/partitions/array_buffer','partition_alloc/partitions/buffer','v8/main/heap','v8/main/heap/large_object_space','v8/workers','malloc','web_cache','blink_gc','webgl')})
  a=mem(rot); print('    ',best[1],flush=True); return a

def hist(n=12):
  for e in json.load(open('d.json')):
    if e.get('ph')!='v': continue
    A=e['args']['dumps'].get('allocators',{}); g=lambda a,k:int(a.get('attrs',{}).get(k,{}).get('value','0'),16)/1e6
    if g(A.get('partition_alloc',{}),'size')<60: continue
    L=sorted(((round(g(a,'size'),1),k.split('/')[-1]) for k,a in A.items() if k.startswith('partition_alloc/partitions/buffer/buckets/')),reverse=True)
    print('    ',L[:n]); 
    W=[(round(g(a,'size')),k) for k,a in A.items() if g(a,'size')>=8 and k.startswith(('web_cache','parkable','blink_obj','font','canvas','media','cc','site_storage','discardable','mojo','extensions','skia','shared'))]
    print('    ',sorted(W,reverse=True)[:14])

import urllib.request
def nova(url):   # aba nova sem depurador ligado durante a carga
  b='http://127.0.0.1:'+PORTA
  v=json.load(urllib.request.urlopen(urllib.request.Request(b+'/json/new?'+url,method='PUT')))
  for t in json.load(urllib.request.urlopen(b+'/json')):
    if t['type']=='page' and t['id']!=v['id']: urllib.request.urlopen(b+'/json/close/'+t['id']).read()

def objetos():   # varre a tela e acha os objetos usáveis: [nome, x, z, telaX, telaY]
  return js("(()=>{const o="+O+",c=o.querySelector('canvas'),r=c.getBoundingClientRect(),V={};for(let i=8;i<152;i++)for(let j=6;j<92;j++){const x=i/160,y=j/100,a=o.hcAura.alvoEm(x,y);if(a?.tipo==='objeto'&&a.pos){const k=a.nome+a.pos.x.toFixed(1)+a.pos.z.toFixed(1);const v=V[k]||(V[k]={n:a.nome,x:+a.pos.x.toFixed(2),z:+a.pos.z.toFixed(2),P:[]});const X=r.x+x*r.width,Y=r.y+y*r.height;if(document.elementFromPoint(X,Y)===c)v.P.push([X,Y])}}return Object.values(V).filter(v=>v.P.length).map(v=>{const mx=v.P.reduce((s,p)=>s+p[0],0)/v.P.length,my=v.P.reduce((s,p)=>s+p[1],0)/v.P.length;v.P.sort((a,b)=>Math.hypot(a[0]-mx,a[1]-my)-Math.hypot(b[0]-mx,b[1]-my));return [v.n,v.x,v.z,...v.P[0]]})})()")
def perto(n,x,y,l=260,a=200,e=2):
  r=cmd('Page.captureScreenshot',{'format':'jpeg','quality':88,'clip':{'x':max(0,x-l/2),'y':max(0,y-a*.6),'width':l,'height':a,'scale':e}}); open(n,'wb').write(base64.b64decode(r['result']['data']))
def jog(): return js("(()=>{const o="+O+",p=o.hcOffice.player(),t=o.hcOffice.tela(p.pos.x,.8,p.pos.z),r=o.querySelector('canvas').getBoundingClientRect();return {...p,tx:r.x+t.x*r.width,ty:r.y+t.y*r.height,acao:globalThis.__hcJogAcao?.clip||null,beber:globalThis.__hcJogBeber?.tipo||null,sofa:globalThis.__hcJogSofa?.fase||null,toast:document.querySelector('.hc-campaign-toast,[class*=toast]')?.textContent?.slice(0,80)}})()")

_pr=memoria.processos
def _processos():
  for i in range(6):
    P=_pr()
    if [p for p in P if p[0]=='renderer' and p[2]>50]: return P
    time.sleep(2)
  return P
memoria.processos=_processos
