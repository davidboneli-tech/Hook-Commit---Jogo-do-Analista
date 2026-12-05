"""1.4.0 · fotos nos porta-retratos (pedido do David, 04/12/2026, item 5f.1 da lista_build_1.4.0).
O porta-retrato é o "Prop_PictureFrame_02" do pacote Pandazole (catálogo pandazole-0234). A peça do David não muda:
o jogo acha o painel da foto na malha da própria peça e desenha a foto por cima, 1,5 mm à frente.
- Painel da foto = o maior triângulo virado para o lado contrário ao das costas (as costas são o maior triângulo do modelo),
  com o par dele no mesmo plano. Retângulo pelo mesmo cálculo das telas (tlRetangulo).
- A foto preenche o painel sem deformar: corta o que sobra nas bordas (como "preencher" no celular).
- Clique no porta-retrato: a foto abre grande na tela. Fecha com clique fora da foto ou Esc.
- Porta-retrato escondido pelo cargo (o do sênior só aparece no sênior) não desenha nem abre a foto.
- Lugar e tamanho dos porta-retratos são do David (editor); aqui só a foto entra. Qual foto vai em qual peça: FOTOS abaixo.
uso como módulo, depois do gaveta_140: h = fotos_140.aplicar(h, pasta_das_fotos)"""
import base64, json, os

# andar (0 térreo, 1 superior), id da peça no editor, arquivo em fotos_retratos/
FOTOS = [
    (0, 'catalog-1796104171474-6u495', 'camila'),   # recepção
    (0, 'catalog-1796411154861-zjjd1', 'sergio'),   # mesa do Sérgio
    (0, 'catalog-1796411348270-g0phs', 'helena'),   # mesa da Helena
    (1, 'catalog-1796411459842-d3up3', 'tereza'),   # andar de cima
    (1, 'catalog-1796420230293-efnfq', 'senior'),   # sala do sênior (cargo senior no editor)
]

CODIGO = r"""
/* ===== [04/12 · porta-retratos] foto no painel do porta-retrato + clique abre grande ===== */
const HC_FOTOS=(()=>{try{return JSON.parse(document.getElementById('hc-fotos140')?.textContent||'[]');}catch(e){return [];}})();
const hcFotoImg=new Map(),hcFotoQuad=new Map();
for(const f of HC_FOTOS){const im=new Image();im.onload=()=>{f.ok=true;};im.src='data:image/jpeg;base64,'+f.jpg;hcFotoImg.set(f.foto,im);}
function hcFotoPeca(f){const F=FLOORS[f.andar];return F?.pieces?.find(q=>String(q.id)===String(f.id))||null;}
function hcFotoPainel(m){const nt=m.length/18,N=t=>{const o=t*18;return tlCruz([m[o+6]-m[o],m[o+7]-m[o+1],m[o+8]-m[o+2]],[m[o+12]-m[o],m[o+13]-m[o+1],m[o+14]-m[o+2]]);};
 let tc=-1,ac=0;for(let t=0;t<nt;t++){const a=Math.hypot(...N(t));if(a>ac){ac=a;tc=t;}}if(tc<0)return null;const nc=tlUni(N(tc));   /* costas */
 let tf=-1,af=0;for(let t=0;t<nt;t++){const n=N(t),a=Math.hypot(...n);if(a>af&&tlPonto(tlUni(n),nc)<-.9){af=a;tf=t;}}if(tf<0)return null;
 const n0=tlUni(N(tf)),p0=[m[tf*18],m[tf*18+1],m[tf*18+2]],l=[];
 for(let t=0;t<nt;t++){const n=N(t);if(Math.hypot(...n)<af*.5||tlPonto(tlUni(n),n0)<.98)continue;if(Math.abs(tlPonto([m[t*18]-p0[0],m[t*18+1]-p0[1],m[t*18+2]-p0[2]],n0))<.003)l.push(t);}
 return tlRetangulo(m,l);}
function hcFotoTextura(f,asp){const im=hcFotoImg.get(f.foto),k='foto-'+f.foto+'-'+asp.toFixed(3);if(HC_TEXTURE_HANDLES.has(k))return k;if(!f.ok)return null;
 const H=1024,W=Math.max(64,Math.round(H*asp)),cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');
 const s=Math.max(W/im.width,H/im.height),w=im.width*s,h=im.height*s;c.drawImage(im,(W-w)/2,(H-h)/2,w,h);   /* preenche sem deformar */
 const handle=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,handle);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,cv);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 HC_TEXTURE_HANDLES.set(k,{handle,ready:true});return k;}
function hcFotoDe(f){const p=hcFotoPeca(f);if(!p||p.deleted||!p.cloneMesh||(typeof isEditorHidden==='function'&&isEditorHidden(p)))return null;
 let q=hcFotoQuad.get(f.id);if(q&&q.v===p.gpuVersion&&q.ref===p.cloneMesh)return q;
 if(q){if(q.gpuBuffer)gl.deleteBuffer(q.gpuBuffer);if(q.gpuUV)gl.deleteBuffer(q.gpuUV);}
 const r=hcFotoPainel(p.cloneMesh);if(!r||r.u1-r.u0<.01||r.v1-r.v0<.01){hcFotoQuad.set(f.id,q={v:p.gpuVersion,ref:p.cloneMesh,nada:true});return q;}
 const d=.0015,P=(u,v)=>[r.c[0]+r.u[0]*u+r.v[0]*v+r.n[0]*d,r.c[1]+r.u[1]*u+r.v[1]*v+r.n[1]*d,r.c[2]+r.u[2]*u+r.v[2]*v+r.n[2]*d];
 const A=P(r.u0,r.v0),B=P(r.u1,r.v0),C=P(r.u1,r.v1),D=P(r.u0,r.v1);
 q={v:p.gpuVersion,ref:p.cloneMesh,asp:(r.u1-r.u0)/(r.v1-r.v0),cantos:[A,B,C,D],mesh:new Float32Array([...A,1,1,1,...B,1,1,1,...C,1,1,1,...A,1,1,1,...C,1,1,1,...D,1,1,1]),
  uv:new Float32Array([0,0,1,1,0,1,1,1,1,0,0,1,1,1,1,0,1,1])};hcFotoQuad.set(f.id,q);return q;}
function hcDesenharFotos(){try{if(editState.on)return;
 for(const f of HC_FOTOS){if(f.andar!==currentFloor)continue;const q=hcFotoDe(f);if(!q||q.nada)continue;const k=hcFotoTextura(f,q.asp);if(!k)continue;
  q.tex||(q.tex={texture:k,factor:[1,1,1,1],uv:q.uv});drawCached(q,q.r||(q.r={gpuVersion:1,cloneMesh:q.mesh}),()=>q.mesh,q.tex);}
}catch(e){globalThis.__hcFotoErro=String(e&&e.stack||e);}}
/* foto grande na tela */
function hcFotoFecha(){const o=globalThis.__hcFotoTela;if(o){o.remove();globalThis.__hcFotoTela=null;}}
function hcFotoAbre(f){hcFotoFecha();const o=document.createElement('div');
 o.style.cssText='position:fixed;inset:0;z-index:2147483000;background:rgba(10,14,20,.78);display:flex;align-items:center;justify-content:center;cursor:zoom-out';
 const im=document.createElement('img');im.src='data:image/jpeg;base64,'+f.jpg;im.alt='';
 im.style.cssText='max-height:88vh;max-width:88vw;border:10px solid #5b3a22;border-radius:4px;box-shadow:0 12px 40px rgba(0,0,0,.6);cursor:default;background:#5b3a22';
 im.addEventListener('pointerup',e=>e.stopPropagation());im.addEventListener('pointerdown',e=>e.stopPropagation());
 o.addEventListener('pointerdown',e=>e.stopPropagation());o.addEventListener('pointerup',e=>{e.stopPropagation();if(e.target===o)hcFotoFecha();});
 o.appendChild(im);(canvas.parentElement||document.body).appendChild(o);globalThis.__hcFotoTela=o;}
window.addEventListener('keydown',e=>{if(globalThis.__hcFotoTela&&e.key==='Escape'){e.stopPropagation();e.preventDefault();hcFotoFecha();}},true);
function hcFotoHull(P){P=P.slice().sort((a,b)=>a.x-b.x||a.y-b.y);const cr=(o,a,b)=>(a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x),lo=[],up=[];
 for(const p of P){while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);}
 for(const p of P.reverse()){while(up.length>1&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);}return lo.slice(0,-1).concat(up.slice(0,-1));}
/* clique no porta-retrato (a caixa da peça inteira, para não precisar acertar a foto miúda) */
function hcFotoClique(pt){try{if(editState.on)return false;
 for(const f of HC_FOTOS){if(f.andar!==currentFloor)continue;const q=hcFotoDe(f);if(!q||q.nada)continue;const m=hcFotoPeca(f).cloneMesh;let c=[1e9,1e9,1e9,-1e9,-1e9,-1e9];
  for(let i=0;i<m.length;i+=6)for(let k=0;k<3;k++){if(m[i+k]<c[k])c[k]=m[i+k];if(m[i+k]>c[k+3])c[k+3]=m[i+k];}
  const P=[];for(const x of [c[0],c[3]])for(const y of [c[1],c[4]])for(const z of [c[2],c[5]])P.push(project({x,y,z}));
  if(P.some(s=>s.x<-1))continue;if(insidePolygon(pt,hcFotoHull(P))){hcFotoAbre(f);return true;}}
}catch(e){globalThis.__hcFotoErro=String(e&&e.stack||e);}return false;}
globalThis.__hcFotos={lista:()=>HC_FOTOS.map(f=>{const q=hcFotoDe(f);return {foto:f.foto,andar:f.andar,id:f.id,pronta:!!f.ok,visivel:!!q&&!q.nada,asp:q?.asp,cantos:q?.cantos};}),abre:n=>{const f=HC_FOTOS.find(x=>x.foto===n);if(f)hcFotoAbre(f);},fecha:hcFotoFecha,
 /* teste: aproxima a câmera do porta-retrato (mesmo andar) e devolve onde ele cai na tela (0–1) */
 peca:n=>hcFotoPeca(HC_FOTOS.find(x=>x.foto===n)),
 ver:n=>{const f=HC_FOTOS.find(x=>x.foto===n),q=f&&hcFotoDe(f);if(!q||q.nada)return null;const c=q.cantos.reduce((a,p)=>[a[0]+p[0]/4,a[1]+p[1]/4,a[2]+p[2]/4],[0,0,0]);setZoom('close');officeFocus={x:c[0],y:c[1],z:c[2],time:30};focusCamera(c[0],c[1],c[2]);return q.cantos.map(p=>project({x:p[0],y:p[1],z:p[2]}));},
 clique:pt=>hcFotoClique(pt)};
"""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


def aplicar(h, pasta):
    assert '[04/12 · porta-retratos]' not in h, 'já tem as fotos'
    assert 'if(hcJogGavClique(p))return;' in h, 'aplicar depois do gaveta_140'
    dados = []
    for andar, pid, nome in FOTOS:
        jpg = base64.b64encode(open(os.path.join(pasta, nome + '.jpg'), 'rb').read()).decode()
        dados.append({'andar': andar, 'id': pid, 'foto': nome, 'jpg': jpg})
    k = h.index('function desenharTelasLeds(')
    h = h[:k] + CODIGO + h[k:]
    h = _troca(h, 'desenharTelasLeds();if(currentFloor===0)', 'desenharTelasLeds();hcDesenharFotos();if(currentFloor===0)', 'desenho das fotos')
    h = _troca(h, 'if(hcJogGavClique(p))return;', 'if(hcFotoClique(p))return;if(hcJogGavClique(p))return;', 'clique no porta-retrato')
    i = h.index('<head>') + len('<head>')
    h = h[:i] + '<script type="application/json" id="hc-fotos140">' + json.dumps(dados, separators=(',', ':')) + '</script>' + h[i:]
    print('porta-retratos:', ', '.join('%s (%s)' % (n, 'térreo' if a == 0 else 'superior') for a, _, n in FOTOS))
    return h
