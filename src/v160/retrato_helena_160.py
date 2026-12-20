"""Pedido do David, 18/12/2026: "deixa o porta-retrato como está, eu quero que fique uma aura igual objetos
interativos e quando eu clicar no porta-retrato da Helena aparece a foto! como o da Camila e do Sérgio".

Causa: a aura escolhe primeiro a pessoa sob o mouse e só depois o objeto. A Helena fica sentada logo atrás
do porta-retrato dela, então o mouse em cima da foto achava a Helena: a aura ia para ela e o clique abria a conversa.
Agora, quando o mouse está dentro do contorno de um porta-retrato com foto, ele ganha da pessoa que está atrás.
A peça não muda (lugar, giro e tamanho continuam os do David).
"""
import hcmod

A = "if(melhor)return melhor;"
B = ("if(melhor){try{for(const f of HC_FOTOS){if(f.andar!==currentFloor)continue;const q=hcFotoDe(f),pf=hcFotoPeca(f);if(!q||q.nada||!pf||pf.deleted)continue;"
     "const c0=auraCaixaPeca(pf),c={nome:'Porta-retrato',...c0,y1:Math.max(c0.y1,c0.y0+.12)},P=auraPontos(c);if(!auraNaCaixa(P,m))continue;const h=auraCasco(P);"
     "if(h.length&&auraDentro(h,m.x,m.y))return {tipo:'objeto',nome:'Porta-retrato',casco:h,pos:{x:(c.box[0]+c.box[2])/2,z:(c.box[1]+c.box[3])/2}};}}catch{}"
     "return melhor;}   /* [18/12 David] porta-retrato na frente de quem está sentado ganha a aura e o clique */")


def aplicar(h):
    return hcmod.trocar(h, A, B, 'porta-retrato da Helena com aura')
