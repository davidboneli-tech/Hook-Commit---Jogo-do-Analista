"""1.7.1 · o jogador com os movimentos do editor (itens 45, 47, 48, 49, 51).
Senta e levanta com o movimento novo (a cadeira recua o que o movimento pede), bebe até o fim, pega a lata na máquina,
abre a gaveta de baixo do arquivo de aço e tira a pasta. Computador antigo: clicar nele abre a foto quando a história já liberou."""
import re
import hcmod


def aplicar(h):
    T = lambda h, a, b, nome, n=1: hcmod.trocar(h, a, b, nome, n)
    # ---- objetos na mão
    h = T(h, "npc.hcMaoCtx={hand:pose.hand,", "npc.hcMaoCtx={obj:pose.obj,temObj:pose.temObj,hand:pose.hand,", 'objeto do colega')
    h = T(h, "if(!pq?.objeto||(n.floor||0)!==currentFloor||!n.vidaPose)continue;", "if(!pq?.objeto||(n.floor||0)!==currentFloor||!n.vidaPose||n.hcMaoCtx?.temObj)continue;", 'objeto antigo da rotina')
    h = T(h, "if(!ctx||agora-ctx.t>250||(n.floor||0)!==currentFloor)continue;", "if(!ctx||ctx.temObj||agora-ctx.t>250||(n.floor||0)!==currentFloor)continue;", 'objeto antigo da mão')
    h = T(h, "globalThis.__hcJogPose=globalThis.__hcJogBeber?.copo?pose:null;", "globalThis.__hcJogObj=pose.obj;globalThis.__hcJogPose=globalThis.__hcJogBeber?.copo&&!pose.temObj?pose:null;", 'objeto do jogador')
    h = T(h, "desenharVida();hcDesenharMaos();", "desenharVida();hcDesenharMaos();hcObjMaos();", 'desenha objetos')
    # ---- sentar e levantar
    h = T(h, "FRONT={x:X,z:1.25},DURATION=1.6;", "FRONT={x:X,z:1.25},HC_RECUO=.48;let DURATION=1.6;   /* [1.7.1] duração e recuo do movimento de sentar */", 'duração')
    h = T(h, "function enter(next){", "function enter(next){if(next==='sit'||next==='rise'){DURATION=selectedPlayer?.meta?.clips?.[next]?.duration||1.6;for(const k of ['sit','rise'])selectedPlayer?.carregar?.(k);}", 'duração por movimento')
    h = hcmod.editar(h, "else if(state==='scoot'){chairZ=.85+.32*smooth(clock/.65)", _cadeira, 'recuo da cadeira')
    h = T(h, "anchor.z=state==='sit'?FRONT.z-.32*smooth(clock/DURATION):FRONT.z-.32*(1-smooth(clock/DURATION));", "anchor.z=state==='sit'?FRONT.z-HC_RECUO*smooth(clock/DURATION):FRONT.z-HC_RECUO*(1-smooth(clock/DURATION));", 'corpo sentando')
    h = T(h, "let k=.08;if(state==='sit')k=.4-.32*smooth(Math.min(1,clock/DURATION));else if(state==='rise')k=.08+.32*smooth(", "let k=.08;if(state==='sit')k=.08+HC_RECUO*(1-smooth(Math.min(1,clock/DURATION)));else if(state==='rise')k=.08+HC_RECUO*smooth(", 'corpo na sala do sênior')
    h = T(h, "FR={x:C.x+d.x*.4,z:C.z+d.z*.4};", "FR={x:C.x+d.x*(.08+HC_RECUO),z:C.z+d.z*(.08+HC_RECUO)};", 'frente da cadeira do sênior')
    h = T(h, "const BEBE=Math.min(5,body.clips.drink_pe?.duration||5)-.05;", "const BEBE=(body.clips.drink_pe?.duration||5)-.05;", '#55 bebe até o fim')
    # ---- altura sentada, medida jogador por jogador (ferramentas_animacao/v171/ajuste_jog.py)
    h = T(h, " if(clip==='walk'){const distance=playerLastPos?", " if(!standing){const s=HC_AJUSTE_JOG[String(selectedPlayerKey).slice(7)]||0,k=smooth(Math.max(0,Math.min(1,clock/DURATION)));anchor.y=(anchor.y||0)+s*(state==='sit'?k:state==='rise'?1-k:1);}   /* [1.7.1] mãos em cima do tampo */\n if(clip==='walk'){const distance=playerLastPos?", 'altura sentada do jogador')
    h = T(h, 'function renderSelectedPlayer(){', 'const HC_AJUSTE_JOG={"fa-junior":0.027,"fa-pleno":0.049,"fa-senior":0.017,"fb-junior":0.039,"fb-pleno":0.051,"fb-senior":0.049,"fc-junior":0.07,"fc-pleno":0.069,"fc-senior":0.032,"ma-junior":0.103,"ma-pleno":0.138,"ma-senior":0.103,"mb-junior":0.098,"mb-pleno":0.15,"mb-senior":0.143,"mc-junior":0.025,"mc-pleno":0.113,"mc-senior":0.149};\nfunction renderSelectedPlayer(){', 'tabela da altura sentada')
    # ---- gaveta de baixo do arquivo de aço
    h = T(h, " pontoDe:al=>hcPontoDe(al),", " gavetaPerto:(p,q,seg)=>{let m=null;for(const [a,id] of globalThis.__hcGavetasLista?.()||[]){if(a!==currentFloor)continue;const c=globalThis.hcGavetaCaixa(a,id);if(!c)continue;const d=Math.hypot((c[0]+c[3])/2-p.x,(c[2]+c[5])/2-p.z);if(d<.6&&(!m||d<m.d))m={d,a,id};}return !!m&&globalThis.hcGaveta(m.a,m.id,q,seg);},   /* [1.7.1] #45 */\n pontoDe:al=>hcPontoDe(al),", '#45 gaveta perto')
    h = T(h, "if(c)globalThis.__hcJogAcao={...u,clip:c,vel:c==='procurar'?1.6:1};}", "if(c)globalThis.__hcJogAcao={...u,clip:c,vel:c==='procurar'?1.6:1};\n"
             "   if(al.nome==='Arquivo'){let n=0;const G=setInterval(()=>{const A=globalThis.__hcJogAcao;if(!A||A.clip!=='procurar'||++n>80){clearInterval(G);return;}if(A.virou&&!A.gav){A.gav=1;setTimeout(()=>{if(globalThis.__hcJogAcao===A)o.gavetaPerto?.(al.pos,'baixo',6.6);},1000);clearInterval(G);}},100);}}   /* [1.7.1] #45 */", '#45 abre a gaveta')
    # ---- computador antigo ao lado do servidor (item 48)
    h = T(h, "function tocarMisterio(p){const o=root.hcOffice,pos=o.player().pos;", "function tocarMisterio(p){const o=root.hcOffice,pos=o.player().pos;\n"
             " if(state.onboarding==='ready'&&o.floor?.()===1){const m=MISTERIOS.find(x=>x.id==='servidor'),c=contextoMisterio();if(m&&m.libera(c))for(const q of [[14.75,1,13.9],[14.75,1.15,13.9],[14.6,.8,13.9],[14.7,1,13.6],[14.7,1,14.2]]){const s=o.tela(...q);if(Math.hypot(s.x-p.x,s.y-p.y)<=.035){hcAndarAte(m.ponto,()=>abrirMisterio(m),1.3);return true;}}}   /* [1.7.1] #48 */\n", '#48 computador antigo')
    h = T(h, ":{tipo:tipo.split(':')[0],id:tipo.split(':')[1],andar:andar??(n.floor||0)};}", ":{tipo:tipo.split(':')[0],id:tipo.split(':')[1],andar:andar??(n.floor||0),nome:n.name,sexo:n.appearance?.sex};}", 'teste: diz quem sai')
    return h


def _cadeira(t):
    n = 0
    for a, b in (("chairZ=.85+.32*smooth", "chairZ=1.17-HC_RECUO+HC_RECUO*smooth"), ("chairZ=1.17-.32*smooth", "chairZ=1.17-HC_RECUO*smooth"), ("chairZ=.85;", "chairZ=1.17-HC_RECUO;"), ("chairZ=.85,", "chairZ=.69,")):
        c = t.count(a); assert c, a; t = t.replace(a, b); n += c
    assert n == 7, n
    return t
