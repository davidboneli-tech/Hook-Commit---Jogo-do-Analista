"""Monta o editor separado a partir de uma build de arquivo único com a correção de memória (ex.: hook_commit_1.2.1.html).
uso: python montar_editor.py entrada.html pasta_saida
Resultado: pasta_saida/index.html + dados/ (sem os modelos dos jogadores, que o editor não usa)."""
import sys, os, re, subprocess, tempfile
src, saida = sys.argv[1:3]
aqui = os.path.dirname(os.path.abspath(__file__))
comp = os.path.join(aqui, '..', 'computador_120')
h = open(src, encoding='utf-8').read()

def troca(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)

# 1. expõe a função que desenha as miniaturas do catálogo (se existir no mesmo escopo)
troca('root.hcEdit={mirrorSel,', "root.hcEdit={thumb:typeof thumb==='function'?thumb:null,setRotationDegrees:typeof setRotationDegrees==='function'?setRotationDegrees:null,undoEdit:typeof undoEdit==='function'?undoEdit:null,setCameraPreset:typeof setCameraPreset==='function'?setCameraPreset:null,npcsLista:()=>npcs,salvarRascunho:()=>{editState.dirty=true;saveDraft();},pontoNoChao:(x,y)=>floorPointAt(x,y,0),focar:(x,y,z)=>focusCamera(x,y,z),pushUndo:typeof pushUndo==='function'?pushUndo:null,updateEditUi:typeof updateEditUi==='function'?updateEditUi:null,som:(n,o)=>{try{somTocar(n,{vol:1,...(o||{})});}catch{}},mirrorSel,")
# 1b. EQUIPE (parte 2): no modo de edição o editor pode tocar uma animação num NPC, mostrar só ele e pôr um objeto na mão
troca("if(!actor||!HC_TEXTURE_HANDLES.get(texture)?.ready)return false;\n let anchor={...npc.placement}",
      "if(!actor||!HC_TEXTURE_HANDLES.get(texture)?.ready)return false;\n if(editState.on&&root.hceSolo&&root.hceSolo!==npc.name)return true;   /* [editor] só este NPC */\n let anchor={...npc.placement}")
troca("if(testeAnim){clip=testeAnim.clip;time=performance.now()/1000-testeAnim.t0;}",
      "if(testeAnim){clip=testeAnim.clip;time=performance.now()/1000-testeAnim.t0;}\n const hceA=editState.on&&root.hceAnim?.nome===npc.name?root.hceAnim:null;if(hceA){clip=hceA.clip;time=hceA.tempo();}   /* [editor] prévia da animação */")
troca(" if(testeAnim)time=performance.now()/1000-testeAnim.t0;\n actor.lastAnchor={...anchor};",
      " if(testeAnim)time=performance.now()/1000-testeAnim.t0;\n if(hceA)time=hceA.tempo();\n actor.lastAnchor={...anchor};")
troca("npc.vidaPose={hand:pose.hand,maoE:pose.maoE,head:pose.head};",
      "npc.vidaPose={hand:pose.hand,maoE:pose.maoE,head:pose.head};if(editState.on)npc.hcePose={hand:pose.hand,maoE:pose.maoE,head:pose.head,angle:anchor.angle||0,clip};")
# 1c. NOMES snake_case: peça nova do catálogo e cópia ganham nome livre em português; regras de móvel aceitam o nome novo
sys.path.insert(0, aqui)
import nomes_snake
h = nomes_snake.patch_regras(h)
troca("name:item.name};p.members=[p.id];",
      "name:(!id&&globalThis.hceApelidoCatalogo?.(key))?globalThis.hceNomeLivre(globalThis.hceApelidoCatalogo(key)):item.name};p.members=[p.id];")
troca("cp.name=(original.name||'Objeto')+' (cópia)';",
      "cp.name=globalThis.hceNomeLivre?globalThis.hceNomeLivre(original.name||'objeto'):(original.name||'Objeto')+' (cópia)';")
MAO = """
/* [editor] objeto na mão do NPC escolhido (prévia): root.hceMao={nome,objeto,mao,frente,lado,altura,giro,escala} */
function hceDesenharMao(){const c=root.hceMao;if(!editState.on||!c||!c.objeto)return;const n=npcs.find(q=>q.name===c.nome);if(!n||!n.hcePose||(n.floor||0)!==currentFloor)return;
 const item=HC_CATALOG_BY_ID.get(c.objeto);if(!item?.base)return;const m=c.mao==='esq'?(n.hcePose.maoE||n.hcePose.hand):n.hcePose.hand;if(!m)return;
 const a=(n.hcePose.angle||0)+(c.giro||0)*Math.PI/180,F=[Math.sin(a),0,Math.cos(a)],R=[Math.cos(a),0,-Math.sin(a)],s=c.escala||1;
 if(!c._m||c._s!==s||c._o!==c.objeto){c._m=item.base.map((x,i)=>i%6<3?x*s:x);c._s=s;c._o=c.objeto;}
 limpezaGpu['hce-mao']||(limpezaGpu['hce-mao']={});
 const f=c.frente||0,l=c.lado||0,u=c.altura||0;desenharObjeto('hce-mao',c._m,{x:m.x+F[0]*f+R[0]*l,y:m.y+u,z:m.z+F[2]*f+R[2]*l},[0,1,0],F);}
"""
FORMAS = """
/* [editor · v11] formas de luz: malhas acesas que o estúdio de luz monta (globalThis.__hcFormas = [{id, andar, sig, mesh}]) */
function hceDesenharFormas(){const L=globalThis.__hcFormas;if(!L||!L.length)return;for(const f of L){if((f.andar||0)!==currentFloor||!f.mesh?.length)continue;
 const e=limpezaGpu['hcf-'+f.id]||(limpezaGpu['hcf-'+f.id]={});drawCached(e,{gpuVersion:f.sig,cloneMesh:f.mesh},()=>f.mesh);}}
"""
k = h.index('function desenharVida(){'); h = h[:k] + MAO + h[k:]
k = h.index('function desenharVida(){'); h = h[:k] + FORMAS + h[k:]
# 1d. VIDA (parte 3): rotina encadeada, ajustes dos lugares e teste com o modo de edição ligado
import vida_motor
h = vida_motor.patch_motor(h)
h = vida_motor.patch_editor(h)
import luz_motor   # estúdio de luz: luzes no shader + câmera para escolher a parte
h = luz_motor.patch_motor(h)
h = luz_motor.patch_editor(h)
sys.path.insert(0, os.path.join(aqui, '..', 'v140'))
import cargo_motor   # [1.4.0] peças por cargo (vista Hoje / Pleno / Sênior)
if 'root.hcCargo=' not in h: h = cargo_motor.patch_motor(h)   # a base t131c já vem com o cargo
import embutidos_motor   # 30/11: sem mouse embutido (Helena, Marcos) e sem o livro verde do Sérgio
h = embutidos_motor.patch_motor(h)
import bichos_motor   # 01/12: objetos que andam pela sala (o ratinho do depósito)
h = bichos_motor.patch_motor(h)
n_chamadas = h.count('desenharVida();')
assert n_chamadas >= 1, 'desenharVida() não é chamada'
h = h.replace('desenharVida();', 'desenharVida();hceDesenharMao();hceDesenharFormas();')
# 2. antes de tudo: um perfil e uma campanha prontos, para o jogo abrir sem diálogo de boas-vindas
SEMENTE = """<script>/* [editor] abre sem seleção de jogador nem diálogos */try{if(!localStorage.getItem('hc-player-profile-v1'))localStorage.setItem('hc-player-profile-v1',JSON.stringify({version:1,name:'Editor',appearanceId:'ma',biographyId:1,careerLevel:'junior'}));
if(!localStorage.getItem('hc-computer-campaign-v1'))localStorage.setItem('hc-computer-campaign-v1',JSON.stringify({schema:1,onboarding:'ready',helenaIntroduced:true,tutorial:3,scenes:{H01:true},missions:{},notes:[],choices:{},cursor:{},asked:{},ambient:[],help:{},activeMain:null,optional:[],afinidade:{},conquistas:[]}));localStorage.setItem('hc-game-calendar-v1',JSON.stringify({elapsed:60}));localStorage.removeItem('hc-day-ended');}catch(e){}
/* no editor, a escolha de jogador e o fim de expediente não abrem */
(()=>{const sm=HTMLDialogElement.prototype.showModal,sh=HTMLDialogElement.prototype.show,bloq=d=>d.id==='hc-player-opening'||d.classList.contains('hc-day-dialog');
HTMLDialogElement.prototype.showModal=function(){if(bloq(this)){window.__hceBloqueou=(window.__hceBloqueou||0)+1;return;}return sm.apply(this,arguments);};
HTMLDialogElement.prototype.show=function(){if(bloq(this))return;return sh.apply(this,arguments);};})();</script>"""
i = h.index('<head>') + len('<head>')
h = h[:i] + SEMENTE + h[i:]
# 3. interface nova (CSS + JS) no fim da página, mais a fonte Nunito
css = open(os.path.join(aqui, 'editor_ui.css'), encoding='utf-8').read()
js = open(os.path.join(aqui, 'editor_ui.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_equipe.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_vida.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_som.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_luz.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_prontos.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_painel.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_juntar.js'), encoding='utf-8').read()
js += chr(10) + open(os.path.join(aqui, 'editor_claude.js'), encoding='utf-8').read()
# tabela de nomes (nomes_snake.py) vem antes da interface
tabela = open(os.path.join(aqui, 'nomes_snake_tabela.json'), encoding='utf-8').read()
js = 'window.__hceNomes=' + tabela.replace('</', '<\\/') + ';' + chr(10) + js
# chaves dos sons do jogo, para o estúdio de som tocar no editor
import json
_i = h.index('const SOM={'); _j = h.index('}', h.index('dados:{', _i) + 7)
js = 'window.__hceSomChaves=' + json.dumps(dict(re.findall(r'(\w+):\(hcDado\("([0-9a-f]+)"\)\)', h[_i:_j + 2]))) + ';' + chr(10) + js
LOGO = """<script>/* símbolo da logo para o topo do editor */(()=>{const t=()=>{try{const im=new Image();im.onload=()=>{const k=im.naturalWidth/1931,c=document.createElement('canvas');c.width=c.height=120;c.getContext('2d').drawImage(im,0,0,430*k,394*k,5,10,110,100);window.__hceLogo=c.toDataURL();const el=document.querySelector('.hce-marca img');if(el)el.src=window.__hceLogo;};im.src='data:image/png;base64,'+hcDado('66163d4a381280a1');}catch(e){}};setTimeout(t,1500);})();</script>"""
FONTE = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;700;800;900&display=swap" rel="stylesheet">'
k = h.rfind('</body>'); assert k > 0
h = h[:k] + FONTE + '<style id="hce-css">\n' + css + '\n</style>' + LOGO + '<script id="hce-js">\n' + js + '\n</script>' + h[k:]
h = re.sub(r'<title>[^<]*</title>', '', h, count=1)   # o nome da página vai no começo (só os primeiros 8 KB são lidos)
i = h.index('<head>') + len('<head>')
h = h[:i] + '<title>Editor Hook &amp; Commit</title>' + h[i:]
tmp = os.path.join(tempfile.gettempdir(), 'hc_editor_unico.html')
open(tmp, 'w', encoding='utf-8', newline='').write(h)
# 4. divide em arquivos (sem os modelos dos jogadores)
env = dict(os.environ, HC_SEM_JOGADORES='1')
subprocess.check_call([sys.executable, os.path.join(comp, 'dividir.py'), tmp, saida], env=env)
os.remove(tmp)
# 5. módulos embutidos viram arquivos .js (página publicada não carrega código data:)
subprocess.check_call([sys.executable, os.path.join(aqui, 'extrair_modulos.py'), saida])
print('editor pronto em', saida)
