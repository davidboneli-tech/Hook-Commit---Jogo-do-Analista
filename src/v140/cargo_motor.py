"""1.4.0 · parte 3: peças por cargo (motor do jogo, também usado pelo editor separado).
Cada peça pode ter p.cargo: 'junior' (só júnior), 'ate_pleno' (júnior e pleno: some no sênior), 'pleno' (do pleno em diante) ou 'senior' (só sênior); sem cargo = sempre.
Ex.: a mesa do jogador fica 'junior' e a Escrivaninha_L 'pleno'. O layout guarda isso em andares[...].cargos.
No editor, root.hcCargo.vista('junior'|'pleno'|'senior') escolhe a vista; no jogo vale o cargo do jogador.
uso como módulo: h = cargo_motor.patch_motor(h)  ·  ou: python cargo_motor.py entrada.html saida.html"""
import sys

MOTOR = r"""
/* [1.4.0] PEÇAS POR CARGO: p.cargo = 'junior' | 'pleno' | 'senior'; escondidas ficam p.ocultoCargo (como a sala do sênior) */
let cargoVista=null;
function cargoAtual(){if(editState.on&&cargoVista)return cargoVista;try{return JSON.parse(localStorage.getItem('hc-player-profile-v1')||'{}').careerLevel||'junior';}catch{return 'junior';}}
function cargoVisivel(c,l){return !c||(c==='junior'?l==='junior':c==='ate_pleno'?l!=='senior':c==='pleno'?l!=='junior':c==='senior'?l==='senior':true);}
function cargoAplicar(semGL){const l=cargoAtual();FLOORS.forEach((F,fi)=>{if(!F.pieces)return;let mexeu=false;
 for(const p of F.pieces){if(!p.cargo&&!p.ocultoCargo)continue;const v=cargoVisivel(p.cargo,l);
  if(v&&p.ocultoCargo){p.ocultoCargo=false;p.deleted=false;applyPiece(F,p);mexeu=true;}
  else if(!v&&!p.deleted){p.ocultoCargo=true;p.deleted=true;applyPiece(F,p);mexeu=true;}}
 if(mexeu&&!semGL)try{refreshGL(fi);}catch{}});}
root.hcCargo={vista:v=>{cargoVista=v||null;cargoAplicar();},aplicar:()=>cargoAplicar(),de:p=>p?.cargo||'',
 definir:(p,c)=>{if(!p)return;if(c)p.cargo=c;else delete p.cargo;cargoAplicar();},atual:()=>cargoAtual(),
 lista:()=>FLOORS.flatMap(F=>(F.pieces||[]).filter(p=>p.cargo).map(p=>({andar:F.name,id:p.id,nome:p.name,cargo:p.cargo,oculta:!!p.ocultoCargo})))};
globalThis.addEventListener('hc-nivel',()=>{try{cargoAplicar();}catch{}});
"""

def troca(h, a, b, n=1):
    assert h.count(a) == n, (h.count(a), a[:80])
    return h.replace(a, b)

def patch_motor(h):
    assert '[1.4.0] PEÇAS POR CARGO' not in h, 'já tem peças por cargo'
    k = h.index('function salaSeniorAplicar(')
    h = h[:k] + MOTOR + h[k:]
    # exporta: cargos e não conta as escondidas por cargo como excluídas
    h = troca(h, "excluidas:F.pieces.filter(p=>p.deleted&&!p.ocultoSenior).map(p=>p.id),",
              "excluidas:F.pieces.filter(p=>p.deleted&&!p.ocultoSenior&&!p.ocultoCargo).map(p=>p.id),cargos:Object.fromEntries(F.pieces.filter(p=>p.cargo).map(p=>[p.id,p.cargo])),")
    # importa: lê os cargos depois das cópias e aplica no fim
    h = troca(h, "for(const cp of ent.copias||[]){const src=F.pieces.find(p=>p.id===cp.origem);if(src)createCopy(F,src,cp.id);}",
              "for(const cp of ent.copias||[]){const src=F.pieces.find(p=>p.id===cp.origem);if(src)createCopy(F,src,cp.id);}\n  for(const [cid,cv] of Object.entries(ent.cargos||{})){const p=F.pieces.find(q=>String(q.id)===String(cid));if(p&&['junior','ate_pleno','pleno','senior'].includes(cv))p.cargo=cv;}")
    h = troca(h, "importNpcLayout(data?.npcs);\n let ok=0,skip=0;",
              "importNpcLayout(data?.npcs);\n let ok=0,skip=0;setTimeout(()=>{try{cargoAplicar();}catch{}},0);")
    # entrar e sair do modo de edição reaplica
    h = troca(h, "try{salaSeniorAplicar();}catch{}editState.allowWallOverlap=false;",
              "try{salaSeniorAplicar();cargoAplicar();}catch{}editState.allowWallOverlap=false;")
    return h

if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    h = open(src, encoding='utf-8').read()
    h = patch_motor(h)
    open(dst, 'w', encoding='utf-8', newline='').write(h)
    print('ok', len(h))
