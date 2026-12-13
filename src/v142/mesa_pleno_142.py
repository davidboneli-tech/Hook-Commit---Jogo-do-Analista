"""1.4.2 · computador travado no pleno (teste do David, 13/12/2026).

Causa: a mesa do pleno (mesa_de_canto_02, em L) tinha UMA barreira quadrada do tamanho dela inteira.
Essa barreira cobria a cadeira do jogador (x 11,35 · z 1,25) e o ponto ao lado onde ele para antes de sentar
(x 10,65 · z 1,25). Por isso o boneco não andava até a mesa e o computador não abria. O sênior usa a mesma
mesa do térreo, então também travava.

Correção (a mesa e a decoração ficam no mesmo lugar):
  1. a mesa de canto ganha duas barreiras no formato do L (o tampo da frente e a aba do lado),
     em vez de um quadrado cheio; o vão da cadeira fica livre, igual ao da mesa do júnior;
  2. o clique na mesa vale também para a aba do lado da mesa nova (antes só a área da mesa antiga).

uso como módulo: h = mesa_pleno_142.aplicar(h)   (h = build arquivo único da 1.4.1, com hcmod.BRUTO ligado)"""
import hcmod

# barreiras da mesa de canto em medidas da própria peça (antes de girar e esticar):
# frente = tampo comprido; lado = aba curta. Conferido no 3D: no mundo viram
# x 10,80–12,60 · z 1,59–2,21 (frente) e x 11,95–12,60 · z 0,69–2,21 (aba).
FUNCOES = (
    "/* [1.4.2] mesa de canto do pleno: barreira em L (era um quadrado cheio que cobria a cadeira) */"
    "function hcMesaCantoL(F,p){if(p.name!=='mesa_de_canto_02'||p.hcL||p.obs.length!==1||!p.copyObstacles||"
    "p.copyObstacles.length!==1||p.copyObstacles[0].join()!=='-0.75,-0.75,0.75,0.75')return;p.hcL=1;"
    "p.copyObstacles=[[0.14,-0.75,0.75,0.75],[-0.75,-0.75,0.75,-0.21]];p.obs.push(F.obsRef.length);"
    "F.obsRef.push([-100,-100,-100,-100]);}"
    "/* [1.4.2] clique em qualquer parte da mesa de canto (quando ela aparece) senta o jogador */"
    "function hcMesaCantoClique(q){if(currentFloor!==0)return false;const F=FLOORS[0];"
    "for(const p of F.pieces){if(p.name!=='mesa_de_canto_02'||p.deleted||p.ocultoCargo||!p.hcL)continue;"
    "for(const oi of p.obs){const b=F.obsRef[oi];if(!b||b[0]<-50)continue;"
    "if(insidePolygon(q,[[b[0],b[1]],[b[2],b[1]],[b[2],b[3]],[b[0],b[3]]].map(([x,z])=>project({x,y:.75,z}))))return true;}}"
    "return false;}"
)


def aplicar(h):
    h = hcmod.trocar(h, "function applyPiece(F,p){",
                     FUNCOES + "function applyPiece(F,p){hcMesaCantoL(F,p);", '1.4.2 barreira em L da mesa de canto')
    h = hcmod.trocar(h, "if(activeRoom==='dados'&&insidePolygon(p,desk)){chooseDesk();return;}",
                     "if(activeRoom==='dados'&&(insidePolygon(p,desk)||hcMesaCantoClique(p))){chooseDesk();return;}",
                     '1.4.2 clique na mesa de canto')
    return h
