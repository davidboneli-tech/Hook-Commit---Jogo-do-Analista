"""Foto ampliada só com o jogador perto do objeto (pedido do David, 19/12/2026).

"Toda foto que se amplia na tela, o jogador deverá estar próximo do objeto (dos respectivos
porta-retratos, da kombi, do gaveteiro/arquivo)."

Antes:
- vitrine da kombi: o clique abria a foto na hora, de qualquer lugar;
- porta-retratos: idem (e, se a cabeça de quem senta atrás estivesse perto do clique, ia para a pessoa);
- mistérios (gaveteiro, arquivo, bilhete...): de longe só aparecia "chegue mais perto" e o jogador não andava.
Agora os três fazem igual: o jogador anda até o objeto e a foto abre quando ele chega. Se já estiver
perto, abre na hora. Um clique em outro lugar no meio do caminho cancela. A peça do cenário não muda.

Depois David: "A foto no arquivo eu quero que a gaveta de baixo abra, tem animação do Mixamo para isso."
O mistério "A gaveta do arquivo" (arquivo de aço do almoxarifado) agora usa o mesmo caminho do clique no
gaveteiro: o jogador vai até a frente do arquivo, vira, faz o "procurar" e a gaveta de baixo abre; a foto
aparece logo depois que a gaveta abre. Se por algum motivo o gaveteiro não pegar o clique, cai no andar-até.
"""
import hcmod

AJUDA_A = "const canvas=$('canvas',root);let pointerStart=null;"
AJUDA_B = ("/* [1.6.0] anda até o objeto e só então abre a foto (vitrine, porta-retratos, mistérios) */\n"
           "var hcIrTimer=null;\n"
           "function hcAndarAte(P,fim,raio){raio=raio||1.6;clearInterval(hcIrTimer);const o=root.hcOffice,pl=o.player().pos;\n"
           " if(Math.hypot(pl.x-P.x,pl.z-P.z)<=raio){fim();return;}\n"
           " setTimeout(()=>{const pl=o.player().pos,cand=[];for(const r of [1.0,1.4,1.9])for(let k=0;k<12;k++){const a=k*Math.PI/6;cand.push({x:P.x+Math.cos(a)*r,z:P.z+Math.sin(a)*r});}\n"
           "  cand.sort((u,v)=>Math.hypot(u.x-pl.x,u.z-pl.z)-Math.hypot(v.x-pl.x,v.z-pl.z));\n"
           "  let alvo=null;for(const c of cand){let ok=false;try{ok=o.walkTo(c);}catch{}if(ok){alvo=c;break;}}\n"
           "  if(!alvo){toast('Não consegui chegar até lá.');return;}\n"
           "  let n=0;hcIrTimer=setInterval(()=>{n++;const q=o.player().pos;if(Math.hypot(q.x-alvo.x,q.z-alvo.z)<.7||Math.hypot(q.x-P.x,q.z-P.z)<=raio&&!o.player().path){clearInterval(hcIrTimer);fim();}"
           "else if(n>160)clearInterval(hcIrTimer);},250);},0);}\n"
           "function hcGavetaMisterio(m){let n=0,viu=false;clearInterval(hcIrTimer);hcIrTimer=setInterval(()=>{n++;const G=globalThis.__hcJogGav;\n"
           " if(n===3&&!G){clearInterval(hcIrTimer);hcAndarAte(m.ponto,()=>abrirMisterio(m),2.2);return;}\n"
           " if(G&&G.aberta&&!viu){viu=true;clearInterval(hcIrTimer);setTimeout(()=>abrirMisterio(m),900);return;}\n"
           " if(n>3&&!G||n>800)clearInterval(hcIrTimer);},150);}   /* gaveta: o clique segue para o gaveteiro (anda, vira, procura, abre) */\n"
           "function hcAbreRetrato(P){try{const F=globalThis.__hcFotos,an=root.hcOffice.floor?.()||0;let best=null,bd=1e9;"
           "for(const f of F.lista()){if(!f.visivel||f.andar!==an)continue;const p=F.peca(f.foto);if(!p)continue;"
           "const x=p.cx+(p.dx||0),z=p.cz+(p.dz||0),d=Math.hypot(x-P.x,z-P.z);if(d<bd){bd=d;best=f.foto;}}if(best)F.abre(best);}catch(e){console.warn('[1.6.0] retrato',e);}}\n"
           + AJUDA_A)

# um clique novo no cenário cancela a ida pendente
MIST_CLIQUE_A = "if(tocarMisterio(p)){root.hcOffice.cancel();"
MIST_CLIQUE_B = "clearInterval(hcIrTimer);var hcTm=tocarMisterio(p);if(hcTm==='gaveta')return;if(hcTm){"

# porta-retrato: sempre tratado aqui (antes da cabeça do NPC que senta atrás)
RETRATO_A = "{const al0=root.hcAura?.alvoEm?.(p.x,p.y);if(al0&&al0.tipo==='objeto'&&al0.nome!=='Porta'&&al0.nome!=='Porta-retrato'){"
RETRATO_B = ("{const ar=root.hcAura?.alvoEm?.(p.x,p.y);if(ar&&ar.nome==='Porta-retrato'&&ar.pos){e.preventDefault();e.stopImmediatePropagation();"
             "hcAndarAte(ar.pos,()=>hcAbreRetrato(ar.pos));return;}}   /* [1.6.0] */\n " + RETRATO_A)

VIT1_A = "if(al0.nome==='Vitrine')abrirVitrine();"
VIT1_B = "if(al0.nome==='Vitrine'){if(al0.pos)hcAndarAte(al0.pos,abrirVitrine);else abrirVitrine();}"
VIT2_A = "if(al.nome==='Vitrine'){e.preventDefault();e.stopImmediatePropagation();abrirVitrine();return;}"
VIT2_B = "if(al.nome==='Vitrine'){e.preventDefault();e.stopImmediatePropagation();if(al.pos)hcAndarAte(al.pos,abrirVitrine);else abrirVitrine();return;}"

MIST_A = ("if(Math.hypot(pos.x-m.ponto.x,pos.z-m.ponto.z)>2.2){toast('Tem alguma coisa ali… chegue mais perto.');return true;}"
          "abrirMisterio(m);return true;}")
MIST_B = ("if(m.id==='gaveta'&&globalThis.__hcGavetasLista){hcGavetaMisterio(m);return 'gaveta';}"
          "hcAndarAte(m.ponto,()=>abrirMisterio(m),2.2);return true;}")


def aplicar(h):
    h = hcmod.trocar(h, AJUDA_A, AJUDA_B, 'fotos perto: andar até o objeto')
    h = hcmod.trocar(h, MIST_CLIQUE_A, MIST_CLIQUE_B, 'fotos perto: clique novo cancela')
    h = hcmod.trocar(h, RETRATO_A, RETRATO_B, 'fotos perto: porta-retrato')
    h = hcmod.trocar(h, VIT1_A, VIT1_B, 'fotos perto: vitrine 1')
    h = hcmod.trocar(h, VIT2_A, VIT2_B, 'fotos perto: vitrine 2')
    h = hcmod.trocar(h, MIST_A, MIST_B, 'fotos perto: mistérios')
    return h
