"""1.7.0 · parte 4 · o jogador usa os objetos (itens 10 e 38 de teste_1.6.0_david.md; pedido de 13/12/2026).
1. Clipes novos dos 18 jogadores (anim_jogador/<player>/, feitos com ferramentas_animacao/orq_jogador_170.py):
   xerox, maquina (agacha e aperta os botões), procurar (pleno e sênior; o júnior já tinha), sofa_sit, sofa_fica, sofa_rise.
   Carregam sob demanda, um arquivo por clipe.
2. Ponto de uso (hcPontoDe): primeiro os pontos que o David marcou no editor para os colegas; sem ponto marcado, a frente
   livre do móvel. O jogador anda até o ponto exato, vira de frente e só então usa. Gente no lugar: tenta o ponto ao lado;
   se não houver, avisa que está ocupado.
3. Sofá: senta, fica sentado até clicar em outro lugar, e levanta antes de andar.
4. Colega não escolhe o lugar onde o jogador está."""
import os, re, json, base64, hashlib
import hcmod

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, 'anim_jogador')
MOD = '"game/npc-models.mjs":"data:text/javascript;base64,'
CLIPES = ('xerox', 'botao', 'maquina', 'procurar', 'sofa_sit', 'sofa_fica', 'sofa_rise')


def clipes(h):
    i = h.index(MOD) + len(MOD); j = h.index('"', i); mods = base64.b64decode(h[i:j]).decode('utf-8'); novos = []; n = 0
    ps = sorted(p for p in os.listdir(PASTA) if p.startswith('player-')); assert len(ps) == 18, len(ps)
    for p in ps:
        km = re.search(r'"/game/npcs/' + re.escape(p) + r'/model\.json":\["application/json","([0-9a-f]+)"\]', mods)
        tag = 'id="hcd-' + km.group(1) + '">'; a = h.index(tag) + len(tag); b = h.index('</script>', a)
        meta = json.loads(base64.b64decode(h[a:b]).decode('utf-8')); ents = ''
        for c in CLIPES:
            f = os.path.join(PASTA, p, c)
            if c in meta['clips']: assert c == 'procurar' and p.endswith('junior'), (p, c); continue
            meta['clips'][c] = json.load(open(f + '.json', encoding='utf-8')); raw = open(f + '.bin.gz', 'rb').read()
            k = hashlib.sha1((c + '|' + p).encode() + raw).hexdigest()[:16]
            novos.append('<script type="application/octet-stream" id="hcd-%s">%s</script>' % (k, base64.b64encode(raw).decode()))
            ents += ',"/game/npcs/%s/%s.bin.gz":["application/octet-stream","%s"]' % (p, c, k); n += 1
        h = h[:a] + base64.b64encode(json.dumps(meta, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode() + h[b:]
        mods = mods.replace(km.group(0), km.group(0) + ents, 1)
    i = h.index(MOD) + len(MOD); j = h.index('"', i); h = h[:i] + base64.b64encode(mods.encode('utf-8')).decode() + h[j:]
    k0 = h.index('<script type="application/octet-stream" id="hcd-'); h = h[:k0] + ''.join(novos) + h[k0:]
    print('clipes do jogador:', n, '·', round(sum(map(len, novos)) / 1e6), 'MB'); return h


# ---------- motor
PONTO = r"""/* [1.7.0] #38 onde o jogador fica para usar um objeto: ponto marcado no editor ou a frente livre do móvel */
const HC_USO_TIPOS={Cafeteira:['cafe'],Bebedouro:['bebedouro'],Copiadora:['xerox'],Impressora:['impressora','fax'],'Máquina de lanches':['lanches'],Arquivo:['arquivo'],Servidor:['servidor','servidor_botao'],'Sofá':['sofa']};
function hcGenteEm(x,z,r){for(const n of npcs){if((n.floor||0)!==currentFloor||root.hcAusentes?.has(n.name))continue;const o=officePoses.get(n.name);if(o?.oculto)continue;
  let p=o?.anchor||n.placement;if(!o&&n.name==='Marcos')p=marcosBody()||p;if(!o&&n.name==='Sérgio')p=sergioBody()||p;if(n.name==='Diarista'&&rotinaDiarista.walker)p=rotinaDiarista.walker.anchor;
  if(p&&Math.hypot(p.x-x,p.z-z)<r)return true;}
 return false;}
function hcPontoDe(al){const P=al.pos,B=al.box||[P.x-.3,P.z-.3,P.x+.3,P.z+.3],sofa=al.nome==='Sofá',tipos=HC_USO_TIPOS[al.nome]||[],C=[];let gente=false;
 const parede=q=>{const L=Math.hypot(P.x-q.x,P.z-q.z);if(L<.25)return false;const k=(L-.2)/L;return hcCruzaParede(q,{x:q.x+(P.x-q.x)*k,z:q.z+(P.z-q.z)*k});};
 const dist=(x,z)=>Math.hypot(Math.max(B[0]-x,0,x-B[2]),Math.max(B[1]-z,0,z-B[3]));   /* distância até a borda do móvel */
 for(const l of vidaLugares(currentFloor)||[]){if(!tipos.includes(l.tipo))continue;if(sofa&&l.seat?dist(l.seat.x,l.seat.z)>.15:dist(l.x,l.z)>1.1)continue;
  C.push({x:l.x,z:l.z,ang:l.ang??Math.atan2(P.x-l.x,P.z-l.z),seat:l.seat,n:(sofa&&!l.seat?6:0)+Math.hypot(l.x-pos.x,l.z-pos.z)*.01});}
 const w=B[2]-B[0],d=B[3]-B[1];
 for(const [ux,uz] of [[0,1],[0,-1],[1,0],[-1,0]]){const meio=(ux?w:d)/2,larg=ux?d:w,lados=sofa&&larg>1.3?[-larg/4,larg/4]:larg>1.3?[0,-larg/4,larg/4]:[0,-.25,.25];
  if(sofa&&larg<Math.max(w,d)-.05)continue;   /* sofá: só pelo lado comprido */
  for(const lat of lados)for(let r=.35;r<=1.15;r+=.1){const q={x:P.x+ux*(meio+r)+(ux?0:lat),z:P.z+uz*(meio+r)+(ux?lat:0)};if(!free(q.x,q.z,'office'))continue;
   const fundo={x:P.x-ux*(meio+.3),z:P.z-uz*(meio+.3)},costas=!free(fundo.x,fundo.z,'office');
   C.push({x:q.x,z:q.z,ang:sofa?Math.atan2(ux,uz):Math.atan2(-ux,-uz),seat:sofa?{x:ux?P.x:q.x,z:ux?q.z:P.z,y:0}:null,n:2+r+(costas?0:1)+Math.abs(lat)*.3+Math.hypot(q.x-pos.x,q.z-pos.z)*.01});break;}}
 if(!sofa)for(let r=.5;r<=1.3;r+=.1)for(let k=0;k<16;k++){const a=k*Math.PI/8,q={x:P.x+Math.cos(a)*r,z:P.z+Math.sin(a)*r};if(free(q.x,q.z,'office'))C.push({...q,ang:Math.atan2(P.x-q.x,P.z-q.z),n:4+r});}
 C.sort((a,b)=>a.n-b.n);
 for(const c of C){if(c.seat&&hcGenteEm(c.seat.x,c.seat.z,.55)||hcGenteEm(c.x,c.z,.5)){gente=true;continue;}
  if(!officeDestinationFree(c)||!sofa&&parede(c))continue;if(Math.hypot(c.x-pos.x,c.z-pos.z)>.1&&!route(pos,c))continue;
  if(!sofa&&c.n>=4&&gente)break;return c;}
 return gente?{ocupado:true}:null;}
"""
SOFA = r"""/* [1.7.0] #38 jogador no sofá: vira, senta, fica até o próximo clique e levanta antes de andar */
function hcJogSofaPose(body){const S=globalThis.__hcJogSofa;if(!S)return null;
 if(editState.on||state!=='floor'||S.andar!==currentFloor||Math.hypot(pos.x-S.x,pos.z-S.z)>.3){globalThis.__hcJogSofa=null;return null;}
 if(S.ult===undefined){S.ult=npcTime;S.t0=npcTime;S.fase='virar';}
 const dt=Math.min(.1,Math.max(0,npcTime-S.ult));S.ult=npcTime;const pronto=['sofa_sit','sofa_fica','sofa_rise'].map(c=>body.carregar?body.carregar(c):!!body.clips[c]).every(Boolean);
 if(S.fase==='virar'){if(path.length||npcTime-S.t0>8){globalThis.__hcJogSofa=null;return null;}if(rotateTo(S.ang,dt)&&pronto){S.fase='sentar';S.t0=npcTime;}else return null;}
 if(!pronto){if(S.fase==='levantar'){globalThis.__hcJogSofa=null;return null;}}
 let t=npcTime-S.t0;const dur=c=>(body.clips[c]?.duration||2.3)-.02,em=u=>({x:S.x+(S.seat.x-S.x)*u,y:(S.seat.y||0)*u,z:S.z+(S.seat.z-S.z)*u,angle:S.ang});
 if(S.fase==='sentar'){if(t<dur('sofa_sit'))return {clip:'sofa_sit',time:t,anchor:em(smooth(Math.min(1,t/dur('sofa_sit'))))};S.fase='fica';S.t0=npcTime;t=0;}
 if(S.fase==='fica'){if(!path.length)return {clip:'sofa_fica',time:t,anchor:em(1)};S.fase='levantar';S.t0=npcTime;t=0;}
 if(t<dur('sofa_rise'))return {clip:'sofa_rise',time:t,anchor:em(1-smooth(Math.min(1,t/dur('sofa_rise'))))};
 angle=S.ang;globalThis.__hcJogSofa=null;return null;}
function hcJogSofaSegura(){const S=globalThis.__hcJogSofa;return !!S&&S.fase&&S.fase!=='virar'&&path.length>0&&npcTime-S.ult<1;}   /* ainda levantando: o caminho espera */
"""
ACAO0 = "function hcJogAcaoPose(body){"
# jogador na campanha: usarObjetoAura
VELHO_INI = " const hcVe=c=>{try{"
VELHO_FIM = "/* [1.6.0] anda até o objeto e só então abre a foto"
NOVO_USO = r""" if(o.player().atDesk){toast('Levante da mesa primeiro.');return;}
 const uso=o.pontoDe?.(al);
 if(uso?.ocupado){toast('Tem gente usando agora. Espere um pouco.');return;}
 if(!uso){toast('Não consegui chegar até lá.');return;}
 const fim=()=>{const u={x:al.pos.x,z:al.pos.z,ang:uso.ang,t0:-1};globalThis.__hcJogBeber=null;globalThis.__hcJogAcao=null;globalThis.__hcJogSofa=null;
  if(al.nome==='Cafeteira'||al.nome==='Bebedouro')globalThis.__hcJogBeber={...u,tipo:al.nome};
  else if(al.nome==='Sofá'){if(uso.seat)globalThis.__hcJogSofa={x:uso.x,z:uso.z,ang:uso.ang,seat:uso.seat,andar:o.floor()};}
  else{const c={Copiadora:'xerox',Impressora:'xerox',Arquivo:'procurar',Servidor:'botao','Máquina de lanches':'maquina'}[al.nome];if(c)globalThis.__hcJogAcao={...u,clip:c,vel:c==='procurar'?1.6:1};}
  o.somUso?.(al.nome,uso);if(!SEM_AVISO.has(al.nome))toast(TEXTO_OBJETO[al.nome]||al.nome+': nada para fazer agora.');};   /* [1.7.0] #38 */
 const longe=()=>{const q=o.player().pos;return Math.hypot(q.x-uso.x,q.z-uso.z);};
 if(longe()<.12){fim();return;}
 if(!o.walkTo({x:uso.x,z:uso.z})){toast('Não consegui chegar até lá.');return;}
 let n=0,parado=0,vez=0;usoObjeto=setInterval(()=>{n++;const q=o.player(),d=longe();
  if(q.state==='floor'&&!q.path){if(d<.15){clearInterval(usoObjeto);fim();return;}
   if(++parado>5){parado=0;if(vez++<2&&d<3)o.walkTo({x:uso.x,z:uso.z});else clearInterval(usoObjeto);}}else parado=0;
  if(q.destino&&Math.hypot(q.destino.x-uso.x,q.destino.z-uso.z)>.1||n>240)clearInterval(usoObjeto);},200);   /* clicou em outro lugar: desiste */
}
"""


def aplicar(h):
    h = clipes(h); T = hcmod.trocar
    h = T(h, "function vidaPontoPerto(", PONTO + "function vidaPontoPerto(", '#38 ponto de uso')
    h = T(h, "if(d.tipo==='sofa')op=op.filter(", "if(d.andar===currentFloor&&!VIDA_TIPOS[d.tipo]?.oculto)op=op.filter(l=>Math.hypot(l.x-pos.x,l.z-pos.z)>.6);if(d.tipo==='sofa')op=op.filter(", '#38 colega não escolhe o lugar do jogador')
    h = T(h, ACAO0, SOFA + ACAO0, '#38 sofá do jogador')
    h = T(h, "A.ang=Math.atan2(A.x-pos.x,A.z-pos.z);}", "A.ang??=Math.atan2(A.x-pos.x,A.z-pos.z);}", '#38 de frente (ação)')
    h = T(h, "B.ang=Math.atan2(B.x-pos.x,B.z-pos.z);}", "B.ang??=Math.atan2(B.x-pos.x,B.z-pos.z);}", '#38 de frente (beber)')
    h = T(h, "const D=Math.min(A.dur||4,body.clips[A.clip].duration||4)-.05;\n if(t<D)return {clip:A.clip,time:t};",
             "const V=A.vel||1,D=(body.clips[A.clip].duration||4)-.05;\n if(t*V<D)return {clip:A.clip,time:t*V};", '#38 movimento inteiro')
    G = "{const b=hcJogAcaoPose(body);if(b){clip=b.clip;time=b.time;anchor={x:pos.x,z:pos.z,angle};}}"
    h = T(h, G, G + "{const b=hcJogSofaPose(body);if(b){clip=b.clip;time=b.time;anchor=b.anchor;}}", '#38 gancho do sofá')
    h = T(h, "if(['floor','approach','clearChair'].includes(state)){\n  stepWalk(dt);", "if(['floor','approach','clearChair'].includes(state)){\n  if(!hcJogSofaSegura())stepWalk(dt);", '#38 levanta antes de andar')
    h = T(h, "obj={tipo:'objeto',nome:c.nome,casco:h,pos:{", "obj={tipo:'objeto',nome:c.nome,casco:h,box:c.box,pos:{", '#38 caixa do objeto')
    h = T(h, "return a&&{tipo:a.tipo,nome:a.nome,pos:a.pos};", "return a&&{tipo:a.tipo,nome:a.nome,pos:a.pos,box:a.box};", '#38 caixa no alvoEm')
    h = T(h, "player:()=>({state,pos:{...pos},path:path.length,atDesk:state==='work'}),",
             "player:()=>({state,pos:{...pos},path:path.length,destino:path.length&&destination?{...destination}:null,atDesk:state==='work'}),\n pontoDe:al=>hcPontoDe(al),   /* [1.7.0] #38 */\n"
             " somUso:(nome,p)=>{const t=(HC_USO_TIPOS[nome]||[])[0],s=nome!=='Sofá'?VIDA_TIPOS[t]?.som:'cadeira';if(s)somTocar(s,{x:p.x,z:p.z,vol:nome==='Sofá'?.35:.8,chave:'jogador'});},", '#38 hcOffice')
    # clique no objeto (campanha)
    def uso(t):
        i = t.index("function usarObjetoAura(al){"); a = t.index(VELHO_INI, i); b = t.index(VELHO_FIM, a)
        return t[:a] + NOVO_USO + t[b:]
    return hcmod.editar(h, 'const TEXTO_OBJETO=', uso, '#38 usarObjetoAura')
