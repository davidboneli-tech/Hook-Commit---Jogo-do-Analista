"""1.7.0 · parte 5 · mesa de trabalho por cargo (item 36 de teste_1.6.0_david.md; pedido de 13/12/2026).
Júnior e pleno: mesa do térreo, sem mudança. Sênior: a cadeira e o Mac da sala dele no 2º andar, onde o David puser no editor.
1. hcM = mesa do sênior (cadeira mais perto do computador dentro da sala). Sem cadeira ou sem computador: volta a valer a do térreo.
2. Sentar lá: a cadeira sai da mesa e vira para o lado livre, o jogador senta e gira de volta para o computador. Levantar é o inverso.
   A cadeira termina sempre no lugar em que o David deixou.
3. "Minha mesa", "Ir para o computador", tecla E, clique na mesa, salvar e carregar sentado: tudo pela mesa do cargo.
4. Objeto pendurado acima de 1,9 m (ar-condicionado) deixa de fazer barreira no chão: fechava a passagem até a cadeira."""
import hcmod

MESA = r"""/* [1.7.0] #36 mesa de trabalho por cargo: sênior trabalha na sala dele, no 2º andar */
let hcM=null,hcAqui=null,hcMesaT=0;   /* hcM = mesa do sênior; hcAqui = a mesma, enquanto o jogador está sentado (ou sentando) nela */
const hcDir=a=>({x:Math.sin(a),z:Math.cos(a)}),hcVolta=a=>Math.atan2(Math.sin(a),Math.cos(a));
function hcMesaAndar(){return hcM?hcM.andar:0;}
function hcMesaAtualiza(){hcMesaT=.5;if(state!=='floor')return;
 if(editState.on||!ehSenior()){if(hcM){hcMesaCadeira(0,hcM);hcM=null;}return;}
 const F=FLOORS[SALA_SENIOR.andar],vale=p=>!p.deleted&&!p.ocultoCargo&&p.cloneMesh,L=salaSeniorPecas().filter(vale),n=p=>(p.name||'')+' '+(p.catalogId||'');
 const pcs=L.filter(p=>/\bmac_|macpro|computador|notebook|monitor/i.test(n(p))&&!/^mesa_/i.test(p.name||''));let melhor=null;
 for(const c of L.filter(p=>/cadeira|poltrona/i.test(p.name||'')))for(const m of pcs){const d=Math.hypot(c.cx+c.dx-m.cx-m.dx,c.cz+c.dz-m.cz-m.dz);if(d<1.5&&(!melhor||d<melhor.d))melhor={d,c,m};}
 if(!melhor){hcM=null;return;}
 const {c,m}=melhor,k=c.id+'|'+c.gpuVersion+'|'+[c,m].map(p=>[p.cx+p.dx,p.cz+p.dz,p.rot||0]).join();if(hcM?.k===k)return;
 const x=c.cx+c.dx,z=c.cz+c.dz,r=hcVolta(Math.atan2(m.cx+m.dx-x,m.cz+m.dz-z)),q=(c.rot||0)*Math.PI/2,ang=hcVolta(-q+Math.round((r+q)/(Math.PI/2))*Math.PI/2);
 hcM={k,andar:SALA_SENIOR.andar,F,cad:c,mac:m,x,z,ang,u:0,geo:null};}
/* de onde o jogador senta: a cadeira recua "rec" metros e vira "gira"; FRENTE é onde ele fica em pé antes de sentar; ESPERA, um passo antes */
function hcMesaGeo(M){if(M.geo||currentFloor!==M.andar)return M.geo;const f=hcDir(M.ang);
 for(const g of [-135,135,180,-90,90])for(let rec=.45;rec<=.95;rec+=.05){const a=M.ang+g*Math.PI/180,d=hcDir(a),C={x:M.x-f.x*rec,z:M.z-f.z*rec},FR={x:C.x+d.x*.4,z:C.z+d.z*.4};
  if(C.x<.38||C.z<.38||!free(FR.x,FR.z))continue;
  for(const b of [0,30,-30,60,-60,90,-90]){const e=hcDir(a+b*Math.PI/180),W={x:FR.x+e.x*.45,z:FR.z+e.z*.45};if(Math.hypot(W.x-C.x,W.z-C.z)<.7||!free(W.x,W.z)||!clear(FR,W))continue;return M.geo={C,gira:g*Math.PI/180,FRENTE:FR,ESPERA:W,ang:hcVolta(a)};}}
 return null;}
/* u: 0 = cadeira no lugar do David; 1 = recuada e virada. Vira na parte de fora do trajeto, para as pernas não baterem na mesa */
function hcMesaPos(M,u){const G=M.geo;if(!G||!u)return {x:M.x,z:M.z,ang:M.ang};const a=smooth(Math.min(1,u/.6)),b=smooth(Math.max(0,(u-.35)/.65));return {x:M.x+(G.C.x-M.x)*a,z:M.z+(G.C.z-M.z)*a,ang:M.ang+G.gira*b};}
function hcMesaCadeira(u,M=hcAqui){if(!M||M.u===u&&u!==1)return;const p=M.cad,m=p.cloneMesh;M.u=u;if(M.v!==p.gpuVersion){M.base=m.slice();M.v=p.gpuVersion;}
 if(!u)m.set(M.base);else{const q=hcMesaPos(M,u),a=q.ang-M.ang,s=Math.sin(a),c=Math.cos(a),b=M.base;for(let i=0;i<m.length;i+=6){const x=b[i]-M.x,z=b[i+2]-M.z;m[i]=q.x+x*c+z*s;m[i+2]=q.z-x*s+z*c;}}
 M.v=++p.gpuVersion;M.k=p.id+'|'+p.gpuVersion+M.k.slice(M.k.indexOf('|',p.id.length+1));}
function hcMesaCorpo(){const M=hcAqui,G=M.geo,q=hcMesaPos(M,M.u);let k=.08;if(state==='sit')k=.4-.32*smooth(Math.min(1,clock/DURATION));else if(state==='rise')k=.08+.32*smooth(Math.min(1,clock/DURATION));const d=hcDir(q.ang);return {x:q.x+d.x*k,z:q.z+d.z*k,angle:q.ang};}
function hcMesaSenta(){if(!hcM||!hcMesaGeo(hcM))return false;hcAqui=hcM;hcMesaCadeira(0);pos={...hcM.geo.FRENTE};angle=hcM.ang;return true;}   /* já sentado (partida carregada) */
/* passo da máquina de estados na mesa do sênior; 'work' continua no caminho comum */
function hcMesaTick(dt){const M=hcAqui,G=M.geo,anda=()=>{stepWalk(dt);if(clock>4&&path.length){pos={...path[path.length-1]};path=[];}return !path.length;};
 const TC=.8,TG=1.3;
 if(state==='pull'){walkBlend*=Math.exp(-dt*12);speed=0;rotateTo(Math.atan2(M.x-pos.x,M.z-pos.z),dt);hcMesaCadeira(Math.min(1,clock/TC));if(clock>=TC){enter('approach');path=[{...G.FRENTE}];}}
 else if(state==='approach'){if(anda()){destination=null;enter('face');}}
 else if(state==='face'){walkBlend*=Math.exp(-dt*12);if(rotateTo(G.ang,dt)&&clock>.3){angle=G.ang;enter('sit');}}
 else if(state==='sit'){if(clock>=DURATION)enter('scoot');}
 else if(state==='scoot'){hcMesaCadeira(1-Math.min(1,clock/TG));if(clock>=TG){hcMesaCadeira(0);angle=M.ang;enter('work');}}
 else if(state==='prepareExit'){if(clock>=.3){workMix=0;enter('back');}}
 else if(state==='back'){hcMesaCadeira(Math.min(1,clock/TG));if(clock>=TG)enter('rise');}
 else if(state==='rise'){if(clock>=DURATION){pos={...G.FRENTE};angle=G.ang;walkBlend=0;enter('clearChair');path=[{...G.ESPERA}];}}
 else if(state==='clearChair'){if(anda())enter('restore');}
 else if(state==='restore'){walkBlend*=Math.exp(-dt*12);hcMesaCadeira(1-Math.min(1,clock/TC));if(clock>=TC){hcMesaCadeira(0);hcAqui=null;enter('floor');if(queuedExit){const p=queuedExit;queuedExit=null;go(p);}}}
 else return false;
 return true;}
function hcMesaClique(q){if(!hcM||currentFloor!==hcM.andar||state!=='floor')return false;const M=hcM,mesa=salaSeniorPecas().filter(p=>!p.deleted&&/^mesa_/i.test(p.name||'')&&(b=>M.x>b[0]-.5&&M.x<b[2]+.5&&M.z>b[1]-.5&&M.z<b[3]+.5)(curBox(p)));
 return [M.cad,M.mac,...mesa].some(p=>{const h=auraCasco(auraPontos(auraCaixaPeca(p)));return h.length&&auraDentro(h,q.x,q.y);});}
"""


def aplicar(h):
    T = lambda h, a, b, nome, n=1: hcmod.trocar(h, a, b, '#36 ' + nome, n)
    h = T(h, "function chooseDesk(){if(currentFloor===1)return;if(state!=='floor')return;toDesk=true;if(!go(SIDE)){",
          MESA + "function chooseDesk(){hcMesaAtualiza();if(currentFloor!==hcMesaAndar())return;if(state!=='floor')return;toDesk=true;if(!go(hcM?hcMesaGeo(hcM)?.ESPERA||{x:-9,z:-9}:SIDE)){", 'ir até a mesa')
    h = T(h, "function tick(dt){clock+=dt;idleTime+=dt;\n",
          "function tick(dt){clock+=dt;idleTime+=dt;if((hcMesaT-=dt)<=0)hcMesaAtualiza();\n if(state==='pull'&&!hcAqui&&hcM&&currentFloor===hcM.andar&&hcMesaGeo(hcM))hcAqui=hcM;   /* [1.7.0] #36 */\n if(hcAqui&&state!=='floor'&&hcMesaTick(dt))return;\n", 'passo')
    h = T(h, "'clearChair','restore'].includes(state);\n if(walking){", "'clearChair','restore'].includes(state)||!!hcAqui;\n if(walking){", 'corpo antigo')
    h = T(h, "let anchor=standing?{x:pos.x,z:pos.z,angle}:{x:X,z:chairZ+.08,angle:0};", "let anchor=standing?{x:pos.x,z:pos.z,angle}:hcAqui?hcMesaCorpo():{x:X,z:chairZ+.08,angle:0};", 'corpo')
    h = T(h, "clip=state;time=clock;anchor.z=state==='sit'?", "clip=state;time=clock;if(!hcAqui)anchor.z=state==='sit'?", 'corpo sentando')
    h = T(h, "root.querySelector('#hc-desk').disabled=currentFloor===1||state!=='floor';", "root.querySelector('#hc-desk').disabled=currentFloor!==hcMesaAndar()||state!=='floor';", 'botão mesa')
    h = T(h, "computerButton.disabled=currentFloor!==0||state!=='work'", "computerButton.disabled=state!=='work'", 'botão computador')
    h = T(h, "{const k=currentFloor+'|'+state+'|'", "{const k=currentFloor+'|'+hcMesaAndar()+'|'+state+'|'", 'botões por cargo')
    h = T(h, "if(activeRoom==='dados'&&(insidePolygon(p,desk)||hcMesaCantoClique(p))){chooseDesk();return;}",
          "if(!hcM&&activeRoom==='dados'&&(insidePolygon(p,desk)||hcMesaCantoClique(p))||hcMesaClique(p)){chooseDesk();return;}", 'clique')
    h = T(h, "if(hcMesaPend&&!floorTrip&&currentFloor===0&&state==='floor')", "if(hcMesaPend&&!floorTrip&&currentFloor===hcMesaAndar()&&state==='floor')", 'depois da escada')
    h = T(h, "irMesa:()=>{if(state==='work')return true;if(currentFloor===1){", "irMesa:()=>{if(state==='work')return true;hcMesaAtualiza();if(currentFloor!==hcMesaAndar()){", 'irMesa')
    h = T(h, "desk:()=>{if(currentFloor!==0)return false;", "desk:()=>{hcMesaAtualiza();if(currentFloor!==hcMesaAndar())return false;", 'desk')
    h = T(h, "if(currentFloor===0&&Math.hypot(SIDE.x-pos.x,SIDE.z-pos.z)<1.8)",
          "if(hcM?currentFloor===hcM.andar&&Math.hypot(hcM.x-pos.x,hcM.z-pos.z)<2.2&&!hcCruzaParede(pos,hcM):currentFloor===0&&Math.hypot(SIDE.x-pos.x,SIDE.z-pos.z)<1.8)", 'tecla E')
    h = T(h, "state='floor';chairAccess=false;\n", "state='floor';chairAccess=false;hcMesaCadeira(0);hcAqui=null;try{salaSeniorAplicar();}catch{}hcMesaAtualiza();   /* [1.7.0] #36 */\n", 'carregar')
    h = T(h, "if(w.atDesk&&currentFloor===0){pos={...FRONT};", "if(w.atDesk&&hcM&&currentFloor===hcM.andar&&hcMesaSenta()){state='work';clock=1;mode=w.mode==='mouse'?'mouse':'typing';}\n  else if(w.atDesk&&currentFloor===0&&!hcM){pos={...FRONT};", 'carregar sentado')
    h = T(h, "if(p.obsFino)obsFinoAjuste(p,tgt);}\n}", "if(p.obsFino)obsFinoAjuste(p,tgt);if(!p.isWall&&!p.isDoor&&!p.exteriorWall&&(p.y0||0)+(p.dy||0)>1.9)tgt.splice(0,4,-100,-100,-100,-100);   /* [1.7.0] #36 pendurado no alto não barra o chão */}\n}", 'pendurado')
    return h
