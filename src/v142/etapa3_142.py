"""1.4.2 · etapa 3 das anotações do David (13/12/2026): objetos do escritório.

(6)  bombonas da despensa contavam como bebedouro: o nome "Galão de água" estava na regra do bebedouro.
(9)  cafeteira do 2º andar: o jogador ia para a sala do Diego. Os pontos em volta do objeto eram escolhidos
     pela distância em linha reta, mesmo com parede no meio. Agora só vale ponto que "vê" o objeto
     (sem parede nem móvel entre os dois), e o mais perto do objeto vem primeiro.
(5)  a animação começava longe do objeto: mesmo remédio (anel mais perto do objeto primeiro).
(12) cafeteira da sala do seu Arnaldo: não usa; aparece um aviso da Renata, como o do banheiro.
(10) porta da sala do sênior: abria e o jogador não entrava. Agora, enquanto a sala está fechada,
     a porta não abre para o jogador (nem por clique, nem parado na frente) e aparece um aviso.
(33) carrinho de limpeza: fica parado no começo do trilho (canto da linha vermelha do David).
     A Lourdes vai até ele no começo da rotina e quando volta do 2º andar, e segue para as salas sem ele.
"""
import hcmod

# (6)
AURA_A = "[/Water Cooler|Galão de água|Bebedouro/i,'Bebedouro']"
AURA_B = "[/Water Cooler|Bebedouro/i,'Bebedouro']"

# (9)(5)(12)
USO_A = "function usarObjetoAura(al){\n const o=root.hcOffice,pl=o.player().pos;clearInterval(usoObjeto);"
USO_B = ("function usarObjetoAura(al){\n const o=root.hcOffice,pl=o.player().pos;clearInterval(usoObjeto);\n"
         " try{const P=al.pos,an=o.floor?.();if(al.nome==='Cafeteira'&&an===1&&P.x>1.88&&P.x<9.06&&P.z>9.83&&!(P.x>4.61&&P.z<12.03)){"
         "avisoRosto('renata','{jogador}, essa cafeteira \\u00e9 do seu Arnaldo. A da copa \\u00e9 para a equipe toda.');return;}}catch{}   /* [1.4.2] #12 */\n"
         " const hcVe=c=>{try{const dx=al.pos.x-c.x,dz=al.pos.z-c.z,L=Math.hypot(dx,dz);for(let s=.15;s<L-.75;s+=.15){if(!o.free(c.x+dx*s/L,c.z+dz*s/L))return false;}return true;}catch{return true;}};   /* [1.4.2] #9 sem parede entre o ponto e o objeto */")
PERTO_A = "if(d<=1.6){fim();return;}"
PERTO_B = "if(d<=1.6&&hcVe(pl)){fim();return;}"
ORDEM_A = "cand.sort((u,v)=>Math.hypot(u.x-pl.x,u.z-pl.z)-Math.hypot(v.x-pl.x,v.z-pl.z));"
ORDEM_B = ("for(const c of cand){c.r=Math.round(Math.hypot(c.x-al.pos.x,c.z-al.pos.z)*10)/10;c.ve=hcVe(c);}"
           "cand.sort((u,v)=>(v.ve-u.ve)||(u.r-v.r)||(Math.hypot(u.x-pl.x,u.z-pl.z)-Math.hypot(v.x-pl.x,v.z-pl.z)));   /* [1.4.2] #9 #5 */")

# (10)
PORTA_A = "function pedirPorta(r,porClique){const c={x:r.p.cx+r.p.dx,z:r.p.cz+r.p.dz},d=Math.hypot(pos.x-c.x,pos.z-c.z);"
PORTA_B = (PORTA_A + "\n if(hcPortaTrancada(c)){r.pedida=false;if(porClique)try{root.dispatchEvent(new CustomEvent('hc-porta-trancada'));}catch{}return true;}   /* [1.4.2] #10 */")
PORTA_FUNC = ("function hcPortaTrancada(c){return !!(typeof salaFechada!=='undefined'&&salaFechada&&currentFloor===1&&c.x<4.25&&c.z<4.7);}   "
              "/* [1.4.2] #10 porta da sala do sênior fechada: não abre para o jogador */\n")
FRENTE_A = "naFrente=dJog<1.1||people.some(q=>distP(q)<1.1);"
FRENTE_B = "naFrente=(dJog<1.1&&!hcPortaTrancada(center))||people.some(q=>distP(q)<1.1);"
AVISO_A = "root.addEventListener('hc-banheiro-proibido',"
AVISO_B = ("root.addEventListener('hc-porta-trancada',()=>avisoRosto('renata','{jogador}, essa sala fica fechada por enquanto. Ela \\u00e9 da equipe s\\u00eanior.'));   /* [1.4.2] #10 */\n"
           + AVISO_A)

# (33)
CARRO_A = ("function limpezaPegou(r){const w=r.walker,pontos=rotinaDiaristaPontos(0),alvo=r.irEscada?LIMPEZA.estacionar:pontos[r.i%pontos.length];\n"
           " r.comCarrinho=true;r.fila=trilhoFila(r.carrinho,alvo);r.andou=0;r.alvo=false;\n"
           " const f=r.fila[0];r.carrinho.ang=Math.atan2(f.x-w.anchor.x,f.z-w.anchor.z);r.fase='virar';}")
CARRO_B = ("function limpezaPegou(r){   /* [1.4.2] #33 o carrinho fica parado no canto: ela passa nele e segue sem ele */\n"
           " r.comCarrinho=false;r.fila=[];r.andou=0;r.alvo=false;r.fase=r.irEscada?'subir':'andar';if(r.irEscada)r.irEscada=false;}")
VOLTA_A = "if(r.andar===0){r.alvo=false;if(r.i>=pontos.length){r.i=0;r.irEscada=true;}r.fase='buscar';return;}"
VOLTA_B = ("if(r.andar===0){r.alvo=false;if(r.i>=pontos.length){r.i=0;r.irEscada=true;}r.fase=(r.irEscada||r.i%3===0)?'buscar':'andar';r.andou=9;return;}"
           "   /* [1.4.2] #33 volta ao carrinho de vez em quando (a cada 3 pontos) */")


def aplicar(h):
    h = hcmod.trocar(h, VOLTA_A, VOLTA_B, '1.4.2 #33 volta ao carrinho de vez em quando')
    h = hcmod.trocar(h, AURA_A, AURA_B, '1.4.2 #6 bombona não é bebedouro')
    h = hcmod.trocar(h, USO_A, USO_B, '1.4.2 #9 #12 uso de objeto')
    h = hcmod.trocar(h, PERTO_A, PERTO_B, '1.4.2 #9 perto sem parede')
    h = hcmod.trocar(h, ORDEM_A, ORDEM_B, '1.4.2 #9 #5 ordem dos pontos')
    h = hcmod.trocar(h, PORTA_A, PORTA_FUNC + PORTA_B, '1.4.2 #10 porta do sênior (clique)')
    h = hcmod.trocar(h, FRENTE_A, FRENTE_B, '1.4.2 #10 porta do sênior (parado na frente)')
    h = hcmod.trocar(h, AVISO_A, AVISO_B, '1.4.2 #10 aviso da porta')
    h = hcmod.trocar(h, CARRO_A, CARRO_B, '1.4.2 #33 carrinho parado')
    return h
