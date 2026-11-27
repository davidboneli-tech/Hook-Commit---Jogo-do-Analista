"""Aplica as mudanças de código da 1.1.2 num HTML de build.
uso: python patch112.py entrada.html saida.html layout.json pasta_objetos"""
import sys, json, re, zlib, base64, hashlib, os
import numpy as np
src, dst, layout_path, OBJ = sys.argv[1:5]
h = open(src, encoding='utf-8').read()
def troca(a, b, n=1):
    global h
    c = h.count(a)
    assert c == n, (c, a[:90])
    h = h.replace(a, b)

# 1. CENÁRIO NOVO (layout de 24/11 do David)
i = h.index('const HC_LAYOUT_PADRAO=') + len('const HC_LAYOUT_PADRAO=')
_, fim = json.JSONDecoder().raw_decode(h, i)
novo = json.load(open(layout_path, encoding='utf-8'))
h = h[:i] + json.dumps(novo, ensure_ascii=False, separators=(',', ':')) + h[fim:]

# 1b. nova revisão do cenário: faz o navegador trocar o rascunho antigo pelo cenário novo (o antigo fica em hc-layout-before-reset-v1)
troca("revision='layout-david-20261122'", "revision='layout-david-20261124'")

# 2. BARREIRAS medidas pelo tamanho ajustado no editor
troca("if(h>.35&&w>.3&&d>.3&&item.category!=='Portas'){p.obs=[F.obsRef.length];F.obsRef.push(b.slice());p.copyObstacles=[b.slice()];}",
      "{const fino=!(h>.35&&w>.3&&d>.3);if(item.category!=='Portas'&&!(fino&&p.isWall)){p.obs=[F.obsRef.length];F.obsRef.push(b.slice());p.copyObstacles=[b.slice()];if(fino)p.obsFino=true;}}   /* [1.1.2] objeto fino (bebedouro, luminária, cabideiro) também tem barreira; obsFinoAjuste decide pelo tamanho ajustado no editor */")
troca("tgt=F.obsRef[oi];if(tilted){tgt.splice(0,4,...curBox(p));}else{tgt[0]=cx+rx-sw;tgt[1]=cz+rz-sd;tgt[2]=cx+rx+sw;tgt[3]=cz+rz+sd;}}",
      "tgt=F.obsRef[oi];if(tilted){tgt.splice(0,4,...curBox(p));}else{tgt[0]=cx+rx-sw;tgt[1]=cz+rz-sd;tgt[2]=cx+rx+sw;tgt[3]=cz+rz+sd;}if(p.obsFino)obsFinoAjuste(p,tgt);}")
troca("function isEditorHidden(p){",
      "/* [1.1.2] Barreira de objeto fino, pelo tamanho AJUSTADO no editor:\n"
      "   altura final < 0,35 m ou apoiado acima de 0,3 m (em cima de mesa) → sem barreira;\n"
      "   no chão e alto → barreira com no mínimo 0,24 m × 0,24 m (0,12 m para cada lado do centro). */\n"
      "function obsFinoAjuste(p,tgt){const alt=(p.y1-p.y0)*(p.sy||1),apoio=(p.y0||0)+(p.dy||0);if(alt<.35||apoio>.3){tgt.splice(0,4,-100,-100,-100,-100);return;}\n"
      " const mx=(tgt[0]+tgt[2])/2,mz=(tgt[1]+tgt[3])/2,hw=Math.max(.12,(tgt[2]-tgt[0])/2),hd=Math.max(.12,(tgt[3]-tgt[1])/2);tgt[0]=mx-hw;tgt[1]=mz-hd;tgt[2]=mx+hw;tgt[3]=mz+hd;}\n"
      "function isEditorHidden(p){")

# 3. PORTAS: comando do jogador ou 1,5 s parado na frente; fechada bloqueia
troca("""  r.jogadorPerto=dJog<1.65;
  const near=people.some(q=>Math.hypot(q.x-center.x,q.z-center.z)<1.65)||(dJog<1.65&&(jogadorAuto||r.pedida))||(r.value>0&&r.value<1&&r.jogadorPerto&&r.abrindoPorJogador);
  r.abrindoPorJogador=near&&dJog<1.65&&!people.some(q=>Math.hypot(q.x-center.x,q.z-center.z)<1.65);""",
"""  r.jogadorPerto=dJog<1.65;
  /* [1.1.2] Regra do David: a porta abre com o comando do jogador (clique ou E) OU depois de 1,5 s com alguém
     (jogador ou NPC) parado na frente (a menos de 1,1 m do centro). Chegar perto não abre. Aberta, fica aberta
     enquanto houver alguém a menos de 1,65 m; fechada, a folha bloqueia a passagem. */
  const distP=q=>Math.hypot(q.x-center.x,q.z-center.z),alguemPerto=dJog<1.65||people.some(q=>distP(q)<1.65),naFrente=dJog<1.1||people.some(q=>distP(q)<1.1);
  r.espera=naFrente?(r.espera||0)+Math.max(0,dt):0;   // segundos com alguém na frente da porta
  if(r.espera>=1.5)r.liberada=true;
  if(!alguemPerto)r.liberada=false;
  const near=(r.pedida&&dJog<1.65)||r.liberada||(r.value>0&&alguemPerto&&r.aberta);
  r.aberta=near;r.abrindoPorJogador=near&&dJog<1.65;""")
troca("function officeDoorBounds(base,indices){",
      "/* [1.1.2] true se (x,z) bate na folha de uma porta que ainda não está toda aberta: ninguém atravessa porta fechada */\n"
      "function portaFechadaNo(x,z){for(const r of officeDoorSpecs[currentFloor]||[]){if(r.p.deleted||r.value>=.95)continue;if(x<r.broad[0]-radius||x>r.broad[2]+radius||z<r.broad[1]-radius||z>r.broad[3]+radius)continue;if(r.leafPolygons.some(poly=>officeDoorHits(x,z,poly)))return true;}return false;}\n"
      "function officeDoorBounds(base,indices){")
troca("const soFolha=jogadorTravado>1&&clear(pos,next);",
      "const soFolha=jogadorTravado>1&&!portaFechadaNo(next.x,next.z)&&clear(pos,next);   /* [1.1.2] porta fechada: espera abrir, não atravessa */")
troca("if(w.travado>.6){w.travado=0;w.atravessarAte=w.clock+1;w.speed=.4;}",
      "if(w.travado>.6&&!portaFechadaNo(next.x,next.z)){w.travado=0;w.atravessarAte=w.clock+1;w.speed=.4;}   /* [1.1.2] diante de porta fechada o NPC espera (ela abre em 1,5 s) */")

# 4. TRILHO DO CARRINHO: desvia da mesinha de centro da recepção (passava por cima dela)
troca("[12.95,10.4],[12.9,11.2],[12.5,13.1]];", "[12.95,10.4],[13.7,11.0],[13.95,11.7],[13.95,12.8],[12.45,13.35]];   /* [1.1.2] desvio pela direita da mesinha da recepção */")

# 5. ROTINAS: gerente e dono não vão ao fax/arquivo; recepcionista ganha o arquivo
troca("'Arnaldo':[['sofa:tv_arnaldo@1',2],['cafe:arnaldo@1',2],['arquivo@1',2],", "'Arnaldo':[['sofa:tv_arnaldo@1',2],['cafe:arnaldo@1',2],")
troca("'Eduardo':[['cafe',2],['xerox@1',2],", "'Eduardo':[['cafe',2],")
troca("'Recepcionista':[['impressora@0',2],['fax',2],", "'Recepcionista':[['impressora@0',2],['fax',2],['arquivo@0',2],")

# 6. ATALHO DE TESTE DE ANIMAÇÕES (tecla T: próximo movimento do NPC mais perto; Shift+T desliga)
troca(" // [GESTO] sentado digitando → gesto sentado (mesma cadeira)",
      " const testeAnim=!editState.on&&root.hcTesteAnim?.nome===npc.name?root.hcTesteAnim:null;if(testeAnim){clip=testeAnim.clip;time=performance.now()/1000-testeAnim.t0;}   /* [1.1.2] atalho T */\n // [GESTO] sentado digitando → gesto sentado (mesma cadeira)")
troca(" actor.lastAnchor={...anchor};\n const pose=actor.update(",
      " if(testeAnim)time=performance.now()/1000-testeAnim.t0;\n actor.lastAnchor={...anchor};\n const pose=actor.update(")
troca("function renderImportedNpc(npc,t){",
      """/* [1.1.2] ATALHO DE TESTE DE ANIMAÇÕES (pedido do David): T = o NPC mais perto do jogador, no mesmo andar, toca o
   próximo movimento da lista dele, na hora, no lugar onde está; Shift+T desliga. Não funciona no editor nem digitando. */
root.hcTesteAnim=null;
function testeAviso(txt){let el=document.getElementById('hc-teste-anim');if(!el){el=document.createElement('div');el.id='hc-teste-anim';el.style.cssText='position:fixed;left:50%;top:14px;transform:translateX(-50%);z-index:3000;background:#1f3b57;color:#fff;font:600 14px Arial,sans-serif;padding:8px 14px;border-radius:8px;box-shadow:0 2px 8px #0004;pointer-events:none';document.body.appendChild(el);}el.textContent=txt;el.style.display='block';clearTimeout(el._t);el._t=setTimeout(()=>{el.style.display='none';},4000);}
document.addEventListener('keydown',e=>{if(e.key!=='t'&&e.key!=='T')return;const el=e.target;if(editState.on||e.ctrlKey||e.altKey||e.metaKey||(el&&(/^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName)||el.isContentEditable)))return;
 if(e.shiftKey){root.hcTesteAnim=null;testeAviso('Teste de animação desligado');return;}
 let alvo=null,dm=1e9;for(const n of npcs){if((n.floor||0)!==currentFloor||!importedNpcModels.get(n.name))continue;const q=officePoses.get(n.name)?.anchor||n.placement,d=Math.hypot(q.x-pos.x,q.z-pos.z);if(d<dm){dm=d;alvo=n;}}
 if(!alvo){testeAviso('Nenhum NPC neste andar');return;}
 const clips=Object.keys(importedNpcModels.get(alvo.name).clips),i=root.hcTesteAnim?.nome===alvo.name?clips.indexOf(root.hcTesteAnim.clip):-1,prox=clips[(i+1)%clips.length];
 root.hcTesteAnim={nome:alvo.name,clip:prox,t0:performance.now()/1000};testeAviso(alvo.name+': '+prox+' ('+(clips.indexOf(prox)+1)+' de '+clips.length+') · T próximo · Shift+T desliga');});
function renderImportedNpc(npc,t){""")

# 7. OBJETOS NOVOS NO CATÁLOGO
OBJS = [  # (pasta, id, nome, categoria, nome no catálogo)
    ('cat_paper', 'novos112-folha_papel', 'Folha de papel', 'Acessórios', 'folha_papel_a4'),
    ('cat_low_poly_computer_desk', 'novos112-mesa_computador_antigo', 'Mesa com computador antigo', 'Mesas', 'mesa_computador_antigo_cadeira'),
    ('cat_low_poly_coke_can', 'novos112-lata_refrigerante', 'Lata de refrigerante', 'Acessórios', 'lata_refrigerante_vermelha'),
    ('cat_Drawer_2', 'novos112-rack_madeira', 'Rack de madeira com gavetas', 'Armazenamento', 'rack_madeira_gavetas'),
]
blocos = []; entradas = []; texs = []; ajustes = {}
def chave(b): return hashlib.sha1(b).hexdigest()[:16]
for pasta, oid, nome, cat, nome_cat in OBJS:
    d = os.path.join(OBJ, pasta); meta = json.load(open(os.path.join(d, 'meta.json')))
    m = np.fromfile(os.path.join(d, 'mesh.bin'), dtype='<f4').reshape(-1, 6).copy()
    m[:, 3:] = np.clip(m[:, 3:], 0, 1) ** (1 / 2.2)   # cor linear do Blender → cor de tela
    raw = zlib.compress(m.astype('<f4').tobytes(), 9); k = chave(raw); blocos.append((k, base64.b64encode(raw).decode()))
    e = {'id': oid, 'name': nome, 'sourceName': pasta[4:], 'pack': 'Novos objetos 1.1.2', 'category': cat, 'size': meta['size'], 'mesh': '@@' + k + '@@', 'hiddenCatalog': False}
    rs = []
    for r in meta['ranges']:
        uv = open(os.path.join(d, r['uv']), 'rb').read(); ru = zlib.compress(uv, 9); ku = chave(ru); blocos.append((ku, base64.b64encode(ru).decode()))
        png = open(os.path.join(d, r['tex']), 'rb').read(); kt = chave(png); blocos.append((kt, base64.b64encode(png).decode()))
        tkey = 'novos112-' + kt[:12]; texs.append((tkey, kt))
        rs.append({'first': r['first'], 'count': r['count'], 'texture': tkey, 'factor': [1, 1, 1, 1], 'uv': '@@' + ku + '@@'})
    if rs: e['textureRanges'] = rs
    entradas.append(e); ajustes[oid] = {'nome': nome_cat, 'conjunto': 'Objetos', 'aparece_no_catalogo': True}
txt = ','.join(json.dumps(e, ensure_ascii=True, separators=(',', ':')) for e in entradas)
txt = re.sub(r'"@@([0-9a-f]{16})@@"', r'(hcDado("\1"))', txt)
i = h.index('const CATALOG=[') + len('const CATALOG=[')
h = h[:i] + txt + ',' + h[i:]
troca('const HC_CATALOGO_AJUSTES={', 'const HC_CATALOGO_AJUSTES={' + ','.join('"%s":%s' % (k, json.dumps(v, ensure_ascii=True, separators=(',', ':'))) for k, v in ajustes.items()) + ',')
troca("if(typeof Image!=='undefined')for(const [key,uri] of Object.entries(HC_TEXTURE_IMAGES)){",
      ''.join("HC_TEXTURE_IMAGES['%s']=('data:image/png;base64,'+hcDado(\"%s\"));\n" % (tk, kt) for tk, kt in texs) + "if(typeof Image!=='undefined')for(const [key,uri] of Object.entries(HC_TEXTURE_IMAGES)){")
# blocos de dados: entram antes do primeiro bloco existente
j = h.index('<script type="application/octet-stream" id="hcd-')
h = h[:j] + ''.join('<script type="application/octet-stream" id="hcd-%s">%s</script>\n' % (k, v) for k, v in blocos) + h[j:]
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h), 'blocos', len(blocos), 'objetos', len(entradas))

# 8. (só testes) hcTest.advance passa a avançar também as portas
h2 = open(dst, encoding='utf-8').read()
a = "seconds=>{for(let t=0;t<seconds;t+=.04){tick(.04);"
assert h2.count(a) == 1
h2 = h2.replace(a, "seconds=>{for(let t=0;t<seconds;t+=.04){tick(.04);tickOfficeDoors(.04);")
open(dst, 'w', encoding='utf-8', newline='').write(h2); print('teste: portas no advance')
