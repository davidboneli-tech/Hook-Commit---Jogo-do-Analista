import sys,os;sys.path.insert(0,'../p4')
A=sys.argv[1:];sys.argv=['x',A[0]]
from jogo import *
from PIL import Image,ImageDraw
import io
def recorte(x,y,z,l=330,a=300,e=1):
  t=js("(()=>{const t="+O+".hcOffice.tela(%s,%s,%s),r="%(x,y,z)+O+".querySelector('canvas').getBoundingClientRect();return [r.x+t.x*r.width,r.y+t.y*r.height]})()")
  r=cmd('Page.captureScreenshot',{'format':'jpeg','quality':92});im=Image.open(io.BytesIO(base64.b64decode(r['result']['data']))).convert('RGB');x,y=int(t[0]-l/2),int(t[1]-a/2);return im.crop((x,y,x+l,y+a))
def folha(L,n,col=5):
  w=max(i.width for _,i in L);h=max(i.height for _,i in L);F=Image.new('RGB',(w*col,(h+16)*((len(L)+col-1)//col)),'white');d=ImageDraw.Draw(F)
  for k,(t,i) in enumerate(L):x,y=k%col*w,k//col*(h+16);F.paste(i,(x,y+16));d.text((x+4,y+2),t,fill='black')
  F.save(n,quality=88)
def andar(f,x=None,z=None):
  js(O+".hcSaveWorld.restore({floor:%d,x:%s,z:%s,angle:0,atDesk:false,mode:'typing',shirt:'blue',zoom:'close'})"%(f,x or (14.1 if f==0 else 17),z or (5.2 if f==0 else 8.6)));time.sleep(1.5)
def gente(): return {n['name']:n for n in js("JSON.stringify("+O+".hcOffice.people().map(n=>({name:n.name,floor:n.floor||0,p:n.placement})))")}
def camera(x,z,y=.7): js("(()=>{const o="+O+".hcOffice;o.locate('Helena');return 1})()")

def abre(url,save):   # põe a partida salva numa página vazia do mesmo endereço e só então abre o jogo
  cmd('Page.enable');cmd('Page.navigate',{'url':url.rsplit('/',1)[0]+'/vazio_teste.txt'});time.sleep(1)
  ev("(()=>{localStorage.clear();const s="+json.dumps(save)+";for(const k in s)localStorage.setItem(k,s[k]);return 1})()");cmd('Page.navigate',{'url':url});time.sleep(1)
