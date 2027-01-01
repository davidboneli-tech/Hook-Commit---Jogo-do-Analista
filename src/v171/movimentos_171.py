"""1.7.1 · os movimentos do editor de animação entram no jogo (itens 40, 41, 45, 47, 49, 51, 53, 54, 55 e 56 de teste_1.7.0_david.md).
1. Clipes: anim/<id do jogo>/<clipe>.bin.gz + .json, assados do próprio editor (ferramentas_animacao/v171/). Troca o que existe, acrescenta o que falta.
2. Objeto na mão: cada clipe traz a posição do objeto quadro a quadro ("obj"); o jogo desenha a malha do editor (hc-obj171).
3. Cadeira: recua e gira, a pessoa levanta com o movimento aprovado e a cadeira volta ao lugar em que o David deixou. Sentar é o inverso.
4. Jogador: senta e levanta com o movimento novo, bebe até o fim, gaveta de baixo abre, lata na máquina.
5. HC_AJUSTE_SENTADO revisto com as mãos e o quadril medidos no lugar de cada um (ajuste.json)."""
import math, struct, os, re, json, base64, hashlib
import hcmod

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, 'anim')
MOD = '"game/npc-models.mjs":"data:text/javascript;base64,'
MAOS = os.path.join(AQUI, '..', '..', '13_editor_publicacao', 'editor_animacao', 'maos')
OBJ = ('copo', 'cafe', 'lata', 'celular', 'pasta', 'lapis')


def clipes(h):
    i = h.index(MOD) + len(MOD); j = h.index('"', i); mods = base64.b64decode(h[i:j]).decode('utf-8'); novos = []; n = t = 0; troca = []
    for p in sorted(os.listdir(PASTA)):
        km = re.search(r'"/game/npcs/' + re.escape(p) + r'/model\.json":\["application/json","([0-9a-f]+)"\]', mods)
        tag = 'id="hcd-' + km.group(1) + '">'; a = h.index(tag) + len(tag); b = h.index('</script>', a)
        meta = json.loads(base64.b64decode(h[a:b]).decode('utf-8')); ents = ''
        for f in sorted(x[:-7] for x in os.listdir(os.path.join(PASTA, p)) if x.endswith('.bin.gz')):
            c = json.load(open(os.path.join(PASTA, p, f + '.json'), encoding='utf-8')); raw = open(os.path.join(PASTA, p, f + '.bin.gz'), 'rb').read(); velho = meta['clips'].get(f)
            if velho and velho.get('distance'): c['distance'] = velho['distance']
            dados = base64.b64encode(raw).decode()
            if velho:
                e = re.search(r'"/game/npcs/' + re.escape(p) + '/' + re.escape(velho['file']) + r'":\["[^"]*","([0-9a-f]+)"', mods); c['file'] = velho['file']; troca.append((e.group(1), dados)); t += 1
            else:
                k = hashlib.sha1((f + '|' + p).encode() + raw).hexdigest()[:16]; novos.append('<script type="application/octet-stream" id="hcd-%s">%s</script>' % (k, dados))
                ents += ',"/game/npcs/%s/%s.bin.gz":["application/octet-stream","%s"]' % (p, f, k); n += 1
            meta['clips'][f] = c
        troca.append((km.group(1), base64.b64encode(json.dumps(meta, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode()))
        mods = mods.replace(km.group(0), km.group(0) + ents, 1)
    mods = motor_modelos(mods); troca = dict(troca)
    i = h.index(MOD) + len(MOD); j = h.index('"', i); h = h[:i] + base64.b64encode(mods.encode('utf-8')).decode() + h[j:]
    # troca os blocos de uma vez só (cada cópia da build tem 450 MB)
    pos = []
    for k, d in troca.items():
        tag = 'id="hcd-' + k + '">'; a = h.index(tag) + len(tag); assert h.find(tag, a) < 0, k; pos.append((a, h.index('</script>', a), d))
    pos.sort(); out = []; u = 0
    for a, b, d in pos: out += [h[u:a], d]; u = b
    k0 = h.index('<script type="application/octet-stream" id="hcd-'); resto = h[u:]; h = ''.join(out) + resto; h = h[:k0] + ''.join(novos) + h[k0:]
    print('clipes trocados:', t, '· novos:', n); return h


def motor_modelos(m):
    def T(a, b):
        nonlocal m
        assert m.count(a) == 1, (m.count(a), a[:80]); m = m.replace(a, b)
    T("['drink','reach','sit','rise','sim'", "['drink','reach','sit','rise','sofa_sit','sofa_rise','maquina','sim'")
    T("return {positions,vertexUV,indices,", """/* [1.7.1] objeto na mão: posição gravada quadro a quadro no editor */
  let obj=null;const ob=c.obj;if(ob&&at>=ob.ini&&at<=ob.fim){const M=ob.m,q=M.length/7,g=Math.max(0,Math.min(q-1,(at-(ob.t0||0))*10)),g0=Math.floor(g)*7,g1=Math.min(q-1,Math.floor(g)+1)*7,gw=g-Math.floor(g);
   let s=0;for(let k=3;k<7;k++)s+=M[g0+k]*M[g1+k];s=s<0?-1:1;const v=[0,1,2,3,4,5,6].map(k=>M[g0+k]*(1-gw)+M[g1+k]*gw*(k>2?s:1)),L=Math.hypot(v[3],v[4],v[5],v[6])||1,ma=(anchor.angle||0)/2,ys=Math.sin(ma),yc=Math.cos(ma),[qx,qy,qz,qw]=v.slice(3).map(x=>x/L);
   obj={id:ob.id,escala:ob.escala||1,p:world(v[0],v[1],v[2]),q:[yc*qx+ys*qz,yc*qy+ys*qw,yc*qz-ys*qx,yc*qw-ys*qy]};}
  return {obj,temObj:!!ob,positions,vertexUV,indices,""")
    return m


CADEIRA = r"""/* ===== [1.7.1] #40 a cadeira dos colegas recua e gira; a pessoa levanta e senta de verdade =====
   c.u: 0 = cadeira no lugar do David; 1 = recuada e virada para o lado livre. */
const HC_CAD=new Map(),HC_CAD_TG=1.15;
const hcCadLado=(c,u)=>{const s=smooth(Math.min(1,u/.7)),g=smooth(Math.max(0,(u-.2)/.8));return {rx:c.rx*s,rz:c.rz*s,g:c.gira*g};};
function hcCadPonto(c,x,z,u){const q=hcCadLado(c,u),s=Math.sin(q.g),k=Math.cos(q.g),dx=x-c.x,dz=z-c.z;return {x:c.x+q.rx+dx*k+dz*s,z:c.z+q.rz-dx*s+dz*k};}
function hcCadPessoa(c,u,anda,s){const p=hcCadPonto(c,c.S.x,c.S.z,u),a=c.S.angle+hcCadLado(c,u).g;return {x:p.x+Math.sin(a)*anda*s,y:(c.S.y||0)*(1-s),z:p.z+Math.cos(a)*anda*s,angle:a};}
function hcCadPeca(n){const p=n.placement,F=FLOORS[n.floor||0];let m=null;for(const q of F.pieces||[]){if(q.deleted||q.ocultoCargo)continue;const x=q.cx+(q.dx||0),z=q.cz+(q.dz||0),d=Math.hypot(x-p.x,z-p.z);
  const solta=q.cloneMesh&&/cadeira|poltrona/i.test(q.name||''),fixa=!q.cloneMesh&&!q.isWall&&!q.isDoor&&q.y0<.05&&q.y1>.9&&q.y1<1.35&&(q.tris?.length||0)>300;
  if((solta&&d<.45||fixa&&d<.2)&&(!m||d<m.d))m={d,p:q,x,z,fixa:!solta};}return m;}
/* só com o andar na tela: acha para que lado a cadeira gira e onde a pessoa fica em pé */
function hcCadGeo(v){const n=v.n,at=importedNpcModels.get(n.name),me=at?.meta?.clips;if(v.cad!==undefined)return v.cad;v.cad=null;if(!me?.rise?.anda||!me?.sit?.anda)return null;
 const S=vidaMesa(n),P=hcCadPeca(n),pre=n.name==='Marcos'||n.name==='Sérgio';if(!P&&!pre)return null;let c=HC_CAD.get(n.name);
 const anda=(me.rise.anda+me.sit.anda)/2,f=hcDir(S.angle),cx=P?P.x:S.x,cz=P?P.z:S.z,pe=v.pe,op=[];
 for(const g of [90,-90,115,-115,65,-65,140,-140,180])for(let rec=.3;rec<=.75;rec+=.09){const G=g*Math.PI/180,q={x:cx,z:cz,S,rx:-f.x*rec,rz:-f.z*rec,gira:G},e=hcCadPessoa(q,1,anda,1),ce={x:cx+q.rx,z:cz+q.rz};
  if(ce.x<.36||ce.z<.36||hcCruzaParede({x:cx,z:cz},ce)||hcCruzaParede(ce,e)||!free(e.x,e.z,'office'))continue;const s0=hcCadPessoa(q,1,anda,.55);if(Math.hypot(s0.x-S.x,s0.z-S.z)<.12)continue;
  op.push({...q,FR:e,n:Math.abs(rec-.48)+Math.abs(Math.abs(g)-90)/120+Math.hypot(e.x-pe.x,e.z-pe.z)*.5});}
 op.sort((a,b)=>a.n-b.n);const longe={x:currentFloor?stairUpper.x:stairGround.x,z:currentFloor?stairUpper.z:stairGround.z},bom=op.slice(0,14).find(q=>route(q.FR,longe,'office'));if(!bom)return null;
 if(c)hcCadPoe(c,0);c={...bom,nome:n.name,andar:n.floor||0,u:0,alvo:0,peca:P?.p||null,fixa:!!P?.fixa,v,base:null};HC_CAD.set(n.name,c);v.cad=c;Object.assign(pe,{x:c.FR.x,z:c.FR.z,angle:c.FR.angle,sem:false});
 for(const k of ['rise','sit'])at.carregar?.(k);return c;}
function hcCadGira(c,b,m,u){const q=hcCadLado(c,u),s=Math.sin(q.g),k=Math.cos(q.g);for(let i=0;i<m.length;i+=6){const x=b[i]-c.x,z=b[i+2]-c.z;m[i]=c.x+q.rx+x*k+z*s;m[i+2]=c.z+q.rz-x*s+z*k;}return m;}
/* põe a cadeira na posição u. Peça solta: mexe na malha dela. Cadeira que é parte do prédio: some do prédio enquanto se mexe e é desenhada à parte */
function hcCadPoe(c,u){if(c.u===u)return;c.u=u;const p=c.peca;if(!p)return;
 if(!c.fixa){const m=p.cloneMesh;if(!m)return;if(c.vv!==p.gpuVersion){c.base=m.slice();}if(!u)m.set(c.base);else hcCadGira(c,c.base,m,u);c.vv=p.gpuVersion=(p.gpuVersion||0)+1;return;}
 const F=FLOORS[c.andar],s=F.scene;if(!c.base&&u){c.base=new Float32Array(p.tris.length*18);p.tris.forEach((t,i)=>c.base.set(s.subarray(t*18,t*18+18),i*18));c.malha=c.base.slice();for(const t of p.tris)for(let k=0;k<3;k++){const o=t*18+k*6;s[o]=s[o+1]=s[o+2]=0;}refreshGL(c.andar);}
 if(!c.base)return;if(!u){p.tris.forEach((t,i)=>s.set(c.base.subarray(i*18,i*18+18),t*18));c.base=null;refreshGL(c.andar);}else{hcCadGira(c,c.base,c.malha,u);c.ver=(c.ver||0)+1;}}
function hcCadMalha(nome,mesh){const c=HC_CAD.get(nome);return c&&c.u&&!c.peca?hcCadGira(c,mesh.slice(),mesh,c.u):mesh;}   /* Marcos e Sérgio: cadeira desenhada à parte */
function hcCadTick(dt){for(const [nome,c] of HC_CAD){const viva=VIDA.ativos.get(nome)===c.v&&!editState.on&&c.andar===currentFloor;
  if(!viva){if(c.andar===currentFloor||c.u)hcCadPoe(c,0);if(VIDA.ativos.get(nome)!==c.v)HC_CAD.delete(nome);else if(c.andar!==currentFloor){c.alvo=0;}continue;}
  if(c.preso>0){c.preso--;continue;}if(c.u!==c.alvo){const d=dt/.9;hcCadPoe(c,c.alvo>c.u?Math.min(1,c.u+d):Math.max(0,c.u-d));}}}
function hcCadDesenha(){for(const c of HC_CAD.values())if(c.fixa&&c.base&&c.u&&c.andar===currentFloor)drawCached(c.gpu||(c.gpu={}),{gpuVersion:c.ver,cloneMesh:c.malha},()=>c.malha);}
/* passo levantar/sentar com a cadeira; devolve false quando não dá (fora da tela, sem lugar livre): vale o jeito antigo */
function hcCadPasso(v,p,dt,visivel,proximo){const n=v.n,w=v.w;if(!visivel||v.andarMesa!==currentFloor)return false;const c=hcCadGeo(v),at=importedNpcModels.get(n.name);if(!c||c!==HC_CAD.get(n.name))return false;
 const sobe=p.f==='levantar',ck=sobe?'rise':'sit',me=at.meta.clips[ck],D=me.duration;if(!at.carregar(ck)){if(v.t>4)return false;v.t-=dt;if(sobe)officePoses.set(n.name,{anchor:{...c.S},clip:'typing',time:npcTime,vida:true});else officePoses.set(n.name,{anchor:{...v.anchor},clip:'idle',time:0,vida:true});return true;}
 const poe=(u,tc)=>{const x=smooth(Math.max(0,Math.min(1,tc/D))),s=sobe?x:1-x;hcCadPoe(c,u);c.preso=3;v.anchor=hcCadPessoa(c,u,me.anda,s);officePoses.set(n.name,{anchor:{...v.anchor},clip:ck,time:Math.min(tc,D-.001),vida:true});};
 if(sobe){if(v.t<.05)somTocar('cadeira',{x:c.x,z:c.z,vol:.45,chave:n.name});
  if(v.t<HC_CAD_TG)poe(v.t/HC_CAD_TG,Math.min(.4,v.t));else poe(1,.4+v.t-HC_CAD_TG);
  if(v.t>=HC_CAD_TG+D-.4){w.anchor.x=v.anchor.x;w.anchor.z=v.anchor.z;w.anchor.angle=v.anchor.angle;c.alvo=0;c.preso=45;proximo();}return true;}
 if(v.t-dt<=0||!v.iniC){if(Math.hypot(w.anchor.x-c.FR.x,w.anchor.z-c.FR.z)>.4)return false;v.iniC={x:w.anchor.x,z:w.anchor.z,angle:w.anchor.angle||0};v.tc=0;}
 c.alvo=1;if(c.u<1||v.tc<.35){v.tc+=dt;const k=smooth(Math.min(1,v.tc/.35)),d=hcVolta(c.FR.angle-v.iniC.angle);v.anchor={x:v.iniC.x+(c.FR.x-v.iniC.x)*k,z:v.iniC.z+(c.FR.z-v.iniC.z)*k,angle:v.iniC.angle+d*k};officePoses.set(n.name,{anchor:{...v.anchor},clip:'idle',time:0,vida:true});v.t0c=v.t;return true;}
 const t=v.t-v.t0c,A=D-.4;if(t<A)poe(1,t);else{const u=Math.min(1,(t-A)/HC_CAD_TG);if(!v.som2){v.som2=1;somTocar('cadeira',{x:c.x,z:c.z,vol:.35,chave:n.name});}poe(1-u,A+.4*Math.max(0,(u-.6)/.4));if(u>=1){hcCadPoe(c,0);c.alvo=0;proximo();}}
 return true;}
/* objetos na mão com a posição do editor */
const HC_OBJ171=(()=>{try{const o=JSON.parse(document.getElementById('hc-obj171').textContent),R={};for(const k in o){const b=Uint8Array.from(atob(o[k]),c=>c.charCodeAt(0)),n=b.length/9,p=new Int16Array(b.buffer,0,n*3),m=new Float32Array(n*6);for(let i=0;i<n;i++)for(let j=0;j<3;j++){m[i*6+j]=p[i*3+j]/1000;m[i*6+3+j]=b[n*6+i*3+j]/255;}R[k]=m;}return R;}catch(e){console.warn('hc-obj171',e);return {};}})(),HC_OBJ171_E={};
function hcObjMao(chave,o,id=o?.id){const base=HC_OBJ171[id];if(!o||!base)return;const e=HC_OBJ171_E[chave+id]||(HC_OBJ171_E[chave+id]={saida:new Float32Array(base.length)}),[x,y,z,w]=o.q,s=o.escala,
  v=[o.p.x,o.p.y,o.p.z,x,y,z,w].map(k=>k.toFixed(3)).join();
 drawCached(e,{gpuVersion:v,cloneMesh:base},()=>{const R=[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],m=e.saida;
  for(let i=0;i<base.length;i+=6){const a=base[i]*s,b=base[i+1]*s,c=base[i+2]*s;m[i]=o.p.x+R[0]*a+R[1]*b+R[2]*c;m[i+1]=o.p.y+R[3]*a+R[4]*b+R[5]*c;m[i+2]=o.p.z+R[6]*a+R[7]*b+R[8]*c;m[i+3]=base[i+3];m[i+4]=base[i+4];m[i+5]=base[i+5];}return m;});}
function hcObjMaos(){const agora=performance.now();for(const n of npcs){const c=n.hcMaoCtx;if(!c?.obj||agora-c.t>250||(n.floor||0)!==currentFloor)continue;const v=VIDA.ativos.get(n.name),l=v?.passos?.[v.k]?.lugar?.tipo;hcObjMao('n-'+n.name,c.obj,c.obj.id==='copo'&&l!=='bebedouro'?'cafe':c.obj.id);}
 const j=globalThis.__hcJogObj;if(j)hcObjMao('jog',j,j.id==='copo'&&globalThis.__hcJogBeber?.tipo!=='Bebedouro'?'cafe':j.id);globalThis.__hcJogObj=null;}
"""


def lata():
    """lata vermelha com faixa branca e borda de metal, no tamanho da lata do editor (que vem sem textura, toda branca)"""
    P, C, N = [], [], 16
    V, B, M = (196, 28, 32), (238, 236, 232), (168, 172, 176)
    niveis = [(-61, 27, M), (-52, 33, V), (-16, 33, B), (10, 33, V), (47, 33, M), (61, 27, M)]
    pt = lambda y, r, a: (round(r * math.cos(a)), y, round(r * math.sin(a)))
    for i in range(N):
        a, b = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N; luz = .86 + .14 * math.cos(a - .8)
        for (y0, r0, cor), (y1, r1, _) in zip(niveis, niveis[1:]):
            q = [pt(y0, r0, a), pt(y1, r1, a), pt(y1, r1, b), pt(y0, r0, b)]; P += [q[0], q[1], q[2], q[0], q[2], q[3]]; C += [tuple(int(c * luz) for c in cor)] * 6
        P += [(0, 61, 0), pt(61, 27, b), pt(61, 27, a), (0, -61, 0), pt(-61, 27, a), pt(-61, 27, b)]; C += [(196, 199, 202)] * 3 + [M] * 3
    return base64.b64encode(b''.join(struct.pack('<3h', *p) for p in P) + bytes(c for k in C for c in k)).decode()


def aplicar(h):
    h = clipes(h); T = lambda h, a, b, nome, n=1: hcmod.trocar(h, a, b, nome, n)
    objs = {k: open(os.path.join(MAOS, k + '.txt')).read().strip() for k in OBJ}
    objs['lata'] = lata()
    k0 = h.index('<script type="application/json" id="hc-maos140">'); h = h[:k0] + '<script type="application/json" id="hc-obj171">' + json.dumps(objs) + '</script>' + h[k0:]
    a = k0 + h[k0:].index('id="hc-maos140">') + len('id="hc-maos140">'); b = h.index('</script>', a); m = json.loads(h[a:b])
    if 'typing' in m.get('Apoio 2', {}): del m['Apoio 2']['typing']   # o lápis da Bianca agora vem do movimento
    h = h[:a] + json.dumps(m) + h[b:]
    aj = json.load(open(os.path.join(AQUI, 'ajuste.json'), encoding='utf-8'))
    h = hcmod.editar(h, "const HC_AJUSTE_SENTADO={", lambda t: re.sub(r"const HC_AJUSTE_SENTADO=\{[^}]*\};[^\n]*", lambda _: "const HC_AJUSTE_SENTADO=" + hcmod.bruto(json.dumps(aj, ensure_ascii=False)) + ";   /* [1.7.1] #41 medido com os movimentos do editor */", t, count=1), '#41 ajuste sentado')
    # ---- cadeira
    h = T(h, "function vidaPasso(v,dt){", CADEIRA + "function vidaPasso(v,dt){", '#40 cadeira')
    h = T(h, " if(p.f==='levantar'||p.f==='sentar'){   /* desliza", " if(visivel&&p.f==='andar'&&v.passos[v.k+1]?.f==='sentar'&&v.andarMesa===currentFloor){const q=v.cad,c=q===undefined?hcCadGeo(v):q;if(c&&q===undefined)v.alvo=false;if(c&&Math.hypot(w.anchor.x-c.FR.x,w.anchor.z-c.FR.z)<1.3)c.alvo=1;}\n"
             " if((p.f==='levantar'||p.f==='sentar')&&!v.semCad){if(hcCadPasso(v,p,dt,visivel,proximo))return;v.semCad=v.k+1;if(v.cad)v.cad.alvo=0;}\n if(v.semCad&&v.semCad!==v.k+1)v.semCad=0;\n if(p.f==='levantar'||p.f==='sentar'){   /* desliza", '#40 passos')
    h = T(h, "function vidaTick(dt){\n", "function vidaTick(dt){\n hcTipos171();hcCadTick(dt);\n", '#40 a cada quadro')
    h = T(h, "function vidaTick(dt){\n", "/* [1.7.1] #49 máquina de lanches: aperta o botão e pega a lata */\nfunction hcTipos171(){for(const [nome,v] of VIDA.ativos)for(const p of v.passos){if(p.f!=='acao'||p.h171)continue;p.h171=1;const t=p.lugar?.tipo,M=importedNpcModels.get(nome);if(t==='lanches'){p.clip='maquina';M?.carregar?.('maquina');}const c=p.clip||VIDA_TIPOS[t]?.clip,d=M?.meta?.clips?.[c]?.duration;if(d&&(c==='maquina'||c==='procurar'))p.dur=d-.05;}}\nfunction vidaTick(dt){\n", '#49 tipo lanches')
    h = T(h, "else if(f.tipo==='lata'){const u=Math.min(1,Math.max(0,a-.4)/.5);", "else if(f.tipo==='lata'){if(a<3.9||a>5.45)continue;const u=Math.min(1,(a-3.9)/.5);", '#49 a lata cai depois dos botões e some quando a pessoa pega')
    h = T(h, "if(f.andar!==currentFloor)continue;\n const item=HC_CATALOG_BY_ID.get(f.id);", "if(f.andar!==currentFloor||f.tipo==='copo')continue;   /* [1.7.1] o copo agora vai na mão */\n const item=HC_CATALOG_BY_ID.get(f.id);", 'copo solto no ar')
    h = T(h, "try{desenharObjeto(f.k,item.base,", "try{desenharObjeto(f.k,f.tipo==='lata'&&HC_OBJ171.lata||item.base,", '#49 lata vermelha na gaveta')
    h = T(h, "hcDesenharFotos();if(currentFloor===0){draw('chair'", "hcDesenharFotos();hcCadDesenha();if(currentFloor===0){draw('chair'", '#40 cadeira do prédio')
    a = "npcCompanion('Marcos',translated(marcosChairBase,marcosChairMesh,0,0,(npcPositionChanged(npcs[1])&&!root.hcCoffee?.enabled?1.17:marcos.chairZ)-1.17))"
    h = T(h, a, "hcCadMalha('Marcos'," + a + ")", '#40 cadeira do Marcos')
    a = "npcCompanion('Sérgio',translated(sergioChairBase,sergioChairMesh,0,0,(npcPositionChanged(npcs[4])?13.19:sergio.chairZ)-13.29))"
    h = T(h, a, "hcCadMalha('Sérgio'," + a + ")", '#40 cadeira do Sérgio')
    return h


# o resto do motor (jogador, objetos, gaveta) fica em jogador_171.py
