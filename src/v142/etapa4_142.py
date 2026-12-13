"""1.4.2 · etapa 4 das anotações do David (13/12/2026): animações e retratos.

Retrato da Bia Andrade: a fala usava o retrato de outra mulher (ruiva, blusa marrom). O certo é o do HookZap
   (loira, óculos, polo marrom com gola laranja). Os outros 4 prestadores (Gilberto, Vera, Davi, Omar) também
   tinham na fala um retrato diferente do HookZap: as falas passam a usar o retrato do HookZap (contato_*).
(2)  o jogador não tinha animação na máquina de lanches, na xerox e no arquivo: agora ele vira para o objeto e
     faz o mesmo movimento dos colegas (lanches = reach, xerox/impressora = xerox, arquivo/servidor = procurar).
     Se o boneco do jogador não tiver o movimento, fica parado como antes (nada quebra). Sofá fica para depois
     (precisa do assento do sofá para o jogador).
(29) Eduardo atravessava a própria mesa para sair: o ponto "em pé" ao lado da cadeira só conferia parede, não
     móvel. Agora o ponto escolhido não pode ter móvel entre a cadeira e ele (vale para todos os NPCs).
"""
import hcmod

RETRATOS = {'gilberto': '2f8f0c5e8a3ea305', 'vera': '715650c279db24b0', 'davi': 'fe952b0def6ea110',
            'omar': 'ef7fb505f25d7943', 'bia': '5c55943fb42fd339'}

ACAO_FUNC = r"""/* [1.4.2] #2 jogador na máquina de lanches, xerox e arquivo: vira e faz o movimento dos colegas */
function hcJogAcaoPose(body){const A=globalThis.__hcJogAcao;if(!A)return null;
 if(editState.on||path.length||state!=='floor'){globalThis.__hcJogAcao=null;return null;}
 if(A.t0<0){A.t0=npcTime;A.ult=npcTime;A.ang=Math.atan2(A.x-pos.x,A.z-pos.z);}
 const dt=Math.min(.1,Math.max(0,npcTime-A.ult));A.ult=npcTime;
 const ok=body.carregar?body.carregar(A.clip):!!body.clips?.[A.clip];
 if(!A.virou){if(rotateTo(A.ang,dt)){A.virou=true;A.t1=npcTime;}return null;}
 const t=npcTime-A.t1;if(!ok||!body.clips?.[A.clip]){if(t>3)globalThis.__hcJogAcao=null;return {clip:'idle',time:idleTime};}
 const D=Math.min(A.dur||4,body.clips[A.clip].duration||4)-.05;
 if(t<D)return {clip:A.clip,time:t};
 globalThis.__hcJogAcao=null;return null;}
"""
BEBER_FUNC = "function hcJogBeberPose(body){"
GANCHO = "{const b=hcJogBeberPose(body);if(b){clip=b.clip;time=b.time;anchor={x:pos.x,z:pos.z,angle};}}"
GANCHO_B = GANCHO + "{const b=hcJogAcaoPose(body);if(b){clip=b.clip;time=b.time;anchor={x:pos.x,z:pos.z,angle};}}"
FIM_A = "globalThis.__hcJogBeber={tipo:al.nome,x:al.pos.x,z:al.pos.z,t0:-1};toast(TEXTO_OBJETO[al.nome]"
FIM_B = ("globalThis.__hcJogBeber={tipo:al.nome,x:al.pos.x,z:al.pos.z,t0:-1};"
         "else{const c={Arquivo:'procurar',Servidor:'procurar','M\\u00e1quina de lanches':'procurar'}[al.nome];"
         "if(c)globalThis.__hcJogAcao={clip:c,x:al.pos.x,z:al.pos.z,t0:-1,dur:al.nome==='Arquivo'?5:3.5};}   /* [1.4.2] #2 (o jogador s\\u00f3 tem 'procurar'; xerox e reach n\\u00e3o existem para ele) */\n"
         "toast(TEXTO_OBJETO[al.nome]")

EMPE_A = "serve=q=>free(q.x,q.z,'office')&&!hcCruzaParede(p,q)&&route(q,escada,'office');"
EMPE_B = ("hcLinhaLivre=q=>{const dx=q.x-p.x,dz=q.z-p.z,L=Math.hypot(dx,dz);for(let s=.3;s<L;s+=.1)if(!free(p.x+dx*s/L,p.z+dz*s/L,'office'))return false;return true;},"
          "serve=q=>free(q.x,q.z,'office')&&!hcCruzaParede(p,q)&&hcLinhaLivre(q)&&route(q,escada,'office');   /* [1.4.2] #29 sem atravessar a mesa */")


def aplicar(h):
    for p, d in RETRATOS.items():
        a = '"%s":{"neutro":("data:image/webp;base64,"+hcDado("%s"))' % (p, d)
        b = '"%s":{"neutro":("data:image/webp;base64,"+hcDado("contato_%s"))' % (p, p)
        h = hcmod.trocar(h, a, b, '1.4.2 retrato da fala: ' + p)
    h = hcmod.trocar(h, BEBER_FUNC, ACAO_FUNC + BEBER_FUNC, '1.4.2 #2 função da ação do jogador')
    h = hcmod.trocar(h, GANCHO, GANCHO_B, '1.4.2 #2 gancho da ação do jogador')
    h = hcmod.trocar(h, FIM_A, FIM_B, '1.4.2 #2 ação ao usar o objeto')
    h = hcmod.trocar(h, EMPE_A, EMPE_B, '1.4.2 #29 ponto em pé sem atravessar a mesa')
    return h
