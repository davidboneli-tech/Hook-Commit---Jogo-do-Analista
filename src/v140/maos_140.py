"""1.4.0 · objeto na mão dos NPCs, como o David configura no editor (aba Equipe → objeto na mão), 04/12/2026.
O editor já guardava no banco (equipe/maos) e mostrava só na prévia; agora vale no jogo.
Formato (o mesmo do editor_equipe.js): {npc: {clipe: {objeto, mao:'dir'|'esq', frente, lado, altura, giro (graus), escala}}}
mais o campo opcional incl (graus), que inclina o objeto (o editor ainda não tem esse controle).
Ex.: Helena com o celular no celular_pe; Bianca (Apoio 2) com a caneta enquanto trabalha (typing).
A conta da posição é a mesma da prévia do editor (hceDesenharMao, montar_editor.py): mão + frente/lado no giro do corpo.
uso como módulo, depois do editor_dados: h = maos_140.aplicar(h, pasta)  (lê pasta/maos.json; sem o arquivo, não faz nada)"""
import json, os

CODIGO = r"""
/* ===== [1.4.0] objeto na mão dos NPCs (editor → Equipe → objeto na mão) ===== */
const HC_MAOS=(()=>{try{return JSON.parse(document.getElementById('hc-maos140')?.textContent||'{}');}catch(e){return {};}})();
globalThis.__hcMaos=HC_MAOS;
function hcDesenharMaos(){const M=globalThis.__hcMaos;if(!M)return;const agora=performance.now();
 for(const n of npcs){const ctx=n.hcMaoCtx;if(!ctx||agora-ctx.t>250||(n.floor||0)!==currentFloor)continue;
  const c=M[n.name]?.[ctx.clip];if(!c||!c.objeto)continue;const item=HC_CATALOG_BY_ID.get(c.objeto);if(!item?.base)continue;
  const m=c.mao==='esq'?(ctx.maoE||ctx.hand):ctx.hand;if(!m)continue;
  const a=(ctx.angle||0)+(c.giro||0)*Math.PI/180,F=[Math.sin(a),0,Math.cos(a)],R=[Math.cos(a),0,-Math.sin(a)],s=c.escala||1;
  if(!c._m||c._s!==s||c._o!==c.objeto){c._m=item.base.map((x,i)=>i%6<3?x*s:x);c._s=s;c._o=c.objeto;}
  const k='hc-mao-'+n.name;limpezaGpu[k]||(limpezaGpu[k]={});
  const f=c.frente||0,l=c.lado||0,u=c.altura||0;
  /* incl (graus, só no jogo por enquanto): inclina o objeto para a frente do corpo (+) ou para trás (−), como uma caneta escrevendo */
  const ic=(c.incl||0)*Math.PI/180,D=[F[0]*Math.sin(ic),Math.cos(ic),F[2]*Math.sin(ic)],FF=ic?[F[0]*Math.cos(ic),-Math.sin(ic),F[2]*Math.cos(ic)]:F;
  try{desenharObjeto(k,c._m,{x:m.x+F[0]*f+R[0]*l,y:m.y+u,z:m.z+F[2]*f+R[2]*l},D,FF);}catch(e){}}}
"""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


def aplicar(h, pasta):
    f = os.path.join(pasta, 'maos.json')
    maos = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    maos = {n: {c: v for c, v in (d or {}).items() if v and v.get('objeto')} for n, d in maos.items()}
    maos = {n: d for n, d in maos.items() if d}
    # a pose da mão de cada NPC, com o clipe e o giro do corpo, a cada quadro
    h = _troca(h, "npc.vidaPose={hand:pose.hand,maoE:pose.maoE,head:pose.head};",
               "npc.vidaPose={hand:pose.hand,maoE:pose.maoE,head:pose.head};npc.hcMaoCtx={hand:pose.hand,maoE:pose.maoE,angle:anchor.angle||0,clip,t:performance.now()};",
               'pose da mão')
    k = h.index('function desenharVida(){')
    h = h[:k] + CODIGO + h[k:]
    n = h.count('desenharVida();')
    assert n >= 1
    h = h.replace('desenharVida();', 'desenharVida();hcDesenharMaos();')
    dados = json.dumps(maos, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    i = h.index('<head>') + len('<head>')
    h = h[:i] + '<script type="application/json" id="hc-maos140">' + dados + '</script>' + h[i:]
    print('objeto na mão:', ', '.join('%s (%s)' % (n, ', '.join(d)) for n, d in maos.items()) or 'nenhum')
    return h
