"""1.4.0 · parte B: o que o editor de cenário gravou passa a valer no jogo.
uso como módulo: h = editor_dados.aplicar(h, pasta)
A pasta tem os documentos tirados do banco do editor (editor_exportar.py):
  layout.json   cenário (andares, npcs, rotas) no formato do exportLayout do jogo
  extras.json   objetos/extras (som, luz, movimento, mouses, .glb)
  vida.json     vida/ajustes (tipos, perfis, lugares fixos, ajustes dos móveis)
  sons.json     {ref: base64 do áudio} dos sons enviados pelo David ('m:id') e das versões editadas já prontas
  glb.json      {id: {cat, nome, base64}} dos .glb importados (opcional)
  maos.json     equipe/maos: o campo dados (JSON) do banco, objeto na mão de cada NPC por clipe (lido por maos_140.py)
O que entra no jogo:
  2.1 cenário salvo (vira o layout padrão; a revisão nova faz o navegador trocar o rascunho antigo)
  2.2 rotinas da aba Vida      2.3 sons dos objetos (quando usam / sempre)      2.4 luzes (estúdio de luz: editor_luz.js)
  2.5 bicho andando (ratinho) e mouses parados      2.6 efeitos (folha, lata, copo)      2.7 .glb importados
"""
import json, os, re

REVISAO = 'layout-david-20261207'   # base; em aplicar() ganha a assinatura do cenário exportado (04/12: cenário novo com a mesma revisão ficava escondido atrás do rascunho do navegador)


def _troca(h, a, b, nome, n=1):
    c = h.count(a)
    assert c == n, (nome, c, a[:90])
    return h.replace(a, b)


def _ler(pasta, nome, padrao=None):
    f = os.path.join(pasta, nome)
    if not os.path.exists(f):
        return padrao
    return json.load(open(f, encoding='utf-8'))


RT = r"""
/* ===== [1.4.0] o que o editor de cenário gravou (som, efeito, bicho, mouses, rotinas) ===== */
const HCE140=(()=>{try{return JSON.parse(document.getElementById('hc-editor140-dados')?.textContent||'{}');}catch(e){return {};}})();
HCE140.extras=HCE140.extras||{pecas:{}};HCE140.extras.pecas=HCE140.extras.pecas||{};
globalThis.__hcEditorExtras=HCE140.extras;
const HCE_SOM={};
function hceSomRef(s){if(!s)return '';if(s.ref)return s.ref;if(s.url)return 'u:'+s.url;if(s.nome)return 'p:'+s.nome;return '';}
function hceSomNome(s){const r=hceSomRef(s);if(HCE_SOM[r])return HCE_SOM[r];if(r.startsWith('p:')&&SOM.dados[r.slice(2)])return r.slice(2);return null;}
function hcePeca(andar,pid){const F=FLOORS[andar];return pid!=null&&F?.pieces?F.pieces.find(q=>String(q.id)===String(pid)&&!q.deleted)||null:null;}
function hcePecaExt(andar,pid){const F=FLOORS[andar];return pid!=null&&F?HCE140.extras.pecas[F.name+'|'+pid]||null:null;}
/* chegou ao lugar da rotina: o som próprio do objeto (se o David pôs) e o efeito do tipo de lugar */
function hceChegou(l,x,z,nome){let tocou=false;try{const e=hcePecaExt(l.andar,l.pid),s=e?.som;
  if(s&&(s.quando||'uso')==='uso'){const nm=hceSomNome(s);if(nm){somTocar(nm,{x,z,vol:s.vol??.8,chave:nome});tocou=true;}}
  const T=VIDA_TIPOS[l.tipo]||{};if(T.efeito)hceEfeito(T.efeito,l);}catch(e){}return tocou;}
/* som "sempre": repete perto do objeto (volume pela distância, como os outros sons do escritório) */
let hceSempreT=0;
function hceSonsSempre(){const t=performance.now();if(t-hceSempreT<250)return;hceSempreT=t;
 for(const [k,e] of Object.entries(HCE140.extras.pecas)){const s=e?.som;if(!s||s.quando!=='sempre')continue;const i=k.indexOf('|'),fi=FLOORS.findIndex(F=>F.name===k.slice(0,i)),p=fi>=0?hcePeca(fi,k.slice(i+1)):null,nm=hceSomNome(s);
  try{somLoop('hce|'+k,nm,!!(p&&nm&&fi===currentFloor),p?{x:p.cx+p.dx,z:p.cz+p.dz,vol:s.vol??.6,andar:fi,alcance:7}:{});}catch(e){}}}
/* efeitos da aba Vida: folha saindo, lata caindo, copo */
const HCE_EF=[],HCE_EF_OBJ={folha:'new37-169',lata:'novos112-lata_refrigerante',copo:'new39-2'};
function hceEfeito(tipo,l){const id=HCE_EF_OBJ[tipo];if(!id||!HC_CATALOG_BY_ID.get(id)?.base)return;const p=hcePeca(l.andar,l.pid),cx=l.alvo?.x??l.x,cz=l.alvo?.z??l.z;
 const topo=p?p.y0+(p.dy||0)+(p.y1-p.y0)*(p.sy||1):.9,dx=l.x-cx,dz=l.z-cz,d=Math.hypot(dx,dz)||1;
 HCE_EF.push({tipo,id,andar:l.andar,t0:performance.now()/1000,cx,cz,topo,ux:dx/d,uz:dz/d,k:'hce-ef'+(hceEfeito.n=((hceEfeito.n||0)+1)%8)});if(HCE_EF.length>8)HCE_EF.shift();}
function hceDesenharEfeitos(){if(!HCE_EF.length)return;const t=performance.now()/1000;for(let i=HCE_EF.length-1;i>=0;i--){const f=HCE_EF[i],a=t-f.t0;if(a>7){HCE_EF.splice(i,1);continue;}if(f.andar!==currentFloor)continue;
 const item=HC_CATALOG_BY_ID.get(f.id);if(!item?.base)continue;limpezaGpu[f.k]||(limpezaGpu[f.k]={});let x=f.cx,z=f.cz,y=f.topo;
 if(f.tipo==='folha'){const u=Math.min(1,a/2.5);x+=f.ux*(.12+.22*u);z+=f.uz*(.12+.22*u);y=Math.max(.3,f.topo-.12);}
 else if(f.tipo==='lata'){const u=Math.min(1,Math.max(0,a-.4)/.5);x+=f.ux*.28;z+=f.uz*.28;y=Math.max(.2,.85-u*u*.65);}
 else if(f.tipo==='copo'){x+=f.ux*.22;z+=f.uz*.22;}
 try{desenharObjeto(f.k,item.base,{x,y,z},[0,1,0],[f.ux,0,f.uz]);}catch(e){}}}
/* formas de luz desenhadas no estúdio (globalThis.__hcFormas, montadas pelo editor_luz.js) */
function hceDesenharFormas(){const L=globalThis.__hcFormas;if(!L||!L.length)return;for(const f of L){if((f.andar||0)!==currentFloor||!f.mesh?.length)continue;
 const e=limpezaGpu['hcf-'+f.id]||(limpezaGpu['hcf-'+f.id]={});drawCached(e,{gpuVersion:f.sig,cloneMesh:f.mesh},()=>f.mesh);}}
function hce140Iniciar(){
 /* sons enviados / editados viram sons do jogo */
 let n=0;for(const [ref,b64] of Object.entries(HCE140.sons||{})){const nm='hce_'+(n++);SOM.dados[nm]=b64;HCE_SOM[ref]=nm;}
 /* mouses da mesa parados e bichos andando */
 root.hcMouseParado={...(root.hcMouseParado||{}),...(HCE140.extras.mouses||{})};
 const A={};for(const [k,e] of Object.entries(HCE140.extras.pecas))if(e?.mov?.tipo==='andar'&&!e.mov.parado)A[k]={raio:(e.mov.amp??80)/100,vel:e.mov.vel??1,frente:e.mov.frente||0};globalThis.__hcAndantes=A;
 /* rotinas da aba Vida (o mesmo que o editor faz ao abrir) */
 const d=HCE140.vida;if(d){for(const [k,t] of Object.entries(d.tipos||{}))VIDA_TIPOS[k]=Object.assign(VIDA_TIPOS[k]||{},Object.fromEntries(Object.entries(t).filter(([,x])=>x!==undefined)));
  if(d.perfis){for(const k of Object.keys(VIDA_PERFIS))delete VIDA_PERFIS[k];Object.assign(VIDA_PERFIS,d.perfis);}
  if(Array.isArray(d.fixos)){VIDA_FIXOS.length=0;VIDA_FIXOS.push(...d.fixos);}
  root.hcVidaAjustes=root.hcVidaAjustes||{moveis:{}};Object.assign(root.hcVidaAjustes.moveis,d.moveis||{});for(const k of Object.keys(VIDA.lugares||{}))delete VIDA.lugares[k];}}
setTimeout(()=>{try{hce140Iniciar();}catch(e){console.warn('editor 1.4.0',e);}},0);
"""


def aplicar(h, pasta):
    assert 'HCE140' not in h, 'essa build já tem os dados do editor'
    lay = _ler(pasta, 'layout.json')
    extras = _ler(pasta, 'extras.json', {}) or {}
    vida = _ler(pasta, 'vida.json')
    sons = _ler(pasta, 'sons.json', {}) or {}
    # 2.1 cenário: troca o layout padrão e a revisão
    if lay:
        j0 = h.index('const HC_LAYOUT_PADRAO=') + len('const HC_LAYOUT_PADRAO=')
        _, fim = json.JSONDecoder().raw_decode(h, j0)
        h = h[:j0] + json.dumps(lay, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[fim:]
        import zlib
        rev = REVISAO + '%010d' % zlib.crc32(json.dumps(lay, sort_keys=True).encode())   # cada cenário exportado = revisão nova
        h = re.sub(r"revision='layout-david-\d+'", "revision='" + rev + "'", h, count=1)
        assert rev in h, 'revisão do layout não encontrada'
        print('revisão do cenário:', rev)
    # 2.2 lugares das rotinas guardam a peça (para o som e o efeito do objeto)
    h = _troca(h, "L.push({tipo:regra[1],andar,x:q.x,z:q.z,ang:Math.atan2(cx-q.x,cz-q.z),nome:p.name,alvo:{x:cx,z:cz}});",
               "L.push({tipo:regra[1],andar,x:q.x,z:q.z,ang:Math.atan2(cx-q.x,cz-q.z),nome:p.name,alvo:{x:cx,z:cz},pid:p.id});", 'lugar com peça')
    h = _troca(h, "if(T.som&&visivel)somTocar(T.som,{x:v.anchor.x,z:v.anchor.z,vol:.8,chave:n.name});",
               "if(visivel&&!hceChegou(p.lugar,v.anchor.x,v.anchor.z,n.name)&&T.som)somTocar(T.som,{x:v.anchor.x,z:v.anchor.z,vol:.8,chave:n.name});", 'som do objeto')
    # código do jogo (mesmo escopo do SOM, VIDA e FLOORS)
    k = h.index('function desenharVida(){')
    h = h[:k] + RT + h[k:]
    h = _troca(h, 'desenharVida();', 'desenharVida();hceDesenharFormas();hceDesenharEfeitos();hceSonsSempre();', 'quadro')
    # editor_luz.js (estúdio de luz) roda no jogo só para acender as partes e pôr as luzes no shader
    aqui = os.path.dirname(os.path.abspath(__file__))
    luz = open(os.path.join(aqui, '..', 'editor_separado', 'editor_luz.js'), encoding='utf-8').read()
    dados = json.dumps({'extras': extras, 'vida': vida, 'sons': sons}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    bloco = ('<script type="application/json" id="hc-editor140-dados">' + dados + '</script>\n'
             '<script id="hc-luz140">window.hceExtras=()=>globalThis.__hcEditorExtras||{pecas:{}};\n' + luz.replace('</script', '<\\/script') + '\n</script>\n')
    # os dados precisam existir antes do código do jogo ler (o JSON é lido no começo); o editor_luz.js entra no fim
    i = h.index('<head>') + len('<head>')
    h = h[:i] + '<script type="application/json" id="hc-editor140-dados">' + dados + '</script>' + h[i:]
    k = h.rfind('</body>')
    h = h[:k] + bloco.split('\n', 1)[1] + h[k:]
    # 2.7 .glb importados no editor (cozinha, estante vermelha, rato): o jogo lê com o mesmo lerGlb do editor
    glb = _ler(pasta, 'glb.json', {}) or {}
    if glb:
        h = _glb(h, glb, os.path.join(aqui, '..', 'editor_separado', 'editor_painel.js'))
    return h


ANCORA_CATALOGO = ("for(const item of CATALOG){if(item.textureRanges)for(const r of item.textureRanges){r.uvData=await unpack(r.uv,Float32Array);delete r.uv;}"
                   "item.base=await unpack(item.mesh,Float32Array);delete item.mesh;if(item.alphaMesh){item.alpha=await unpack(item.alphaMesh,Uint8Array);delete item.alphaMesh;}}")


def _glb(h, glb, painel):
    """Os .glb vão num <script type=application/json> no <head> e viram itens do CATALOG antes de o cenário ser montado."""
    src = open(painel, encoding='utf-8').read()
    i = src.index('async function lerGlb(buf,nome){')
    j = src.index('function entrarNoCatalogo(', i)
    ler = src[i:j].rstrip().replace('async function lerGlb(', 'async function hcLerGlb(', 1)
    assert 'hcLerGlb' not in h
    codigo = ('\n/* [1.4.0] 2.7 .glb importados no editor de cenário: mesmo leitor do editor (editor_painel.js) */\n' + ler + '\n'
              "{let G={};try{G=JSON.parse(document.getElementById('hc-glb140')?.textContent||'{}');}catch(e){}\n"
              " for(const [id,g] of Object.entries(G)){try{const u=Uint8Array.from(atob(g.b64),c=>c.charCodeAt(0));const it=await hcLerGlb(u.buffer,g.nome);"
              "it.id=id;if(g.cat)it.category=g.cat;it.hiddenCatalog=false;const k=CATALOG.findIndex(c=>c.id===id);if(k>=0)CATALOG[k]=it;else CATALOG.push(it);HC_CATALOG_BY_ID.set(id,it);}"
              "catch(e){console.warn('.glb do editor',id,e);}}}\n")
    h = _troca(h, ANCORA_CATALOGO, ANCORA_CATALOGO + codigo, 'catálogo .glb')
    dados = json.dumps(glb, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    i = h.index('<head>') + len('<head>')
    return h[:i] + '<script type="application/json" id="hc-glb140">' + dados + '</script>' + h[i:]
