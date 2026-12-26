"""1.7.0 · última parte · ninguém troca de lugar de uma vez (item 6 de teste_1.6.0_david.md).
Causa: quem saía da mesa com o jogador no outro andar ganhava pontos sem conferir; na chegada do jogador não havia rota
e a pessoa era posta direto no destino. Agora:
1. hcRotaCerta: sem rota, sai do aperto a pé, vai ao ponto livre mais perto do destino e, em último caso, anda em linha reta.
2. Quando o andar aparece, os pontos são conferidos antes do primeiro quadro (só aí a pessoa pode ser reposta: ninguém viu).
3. Sentar e levantar começam de onde a pessoa está; o corpo vira aos poucos ao chegar.
4. Escada: a posição do andar de antes não aparece mais por um quadro no andar novo.
5. Virada do dia: quem está à vista termina o que estava fazendo. Renata volta da integração e senta.
6. A mesma regra para a Lourdes."""
import hcmod

ROTA = r"""/* [1.7.0] #6 rota que nunca falha: devolve o ponto aonde a pessoa vai de verdade. novo = acabou de aparecer (pode ser reposta) */
function hcAneis(c,r1,serve){for(let r=.2;r<=r1;r+=.2)for(let k=0;k<16;k++){const q={x:c.x+r*Math.cos(k*Math.PI/8),z:c.z+r*Math.sin(k*Math.PI/8)};if(free(q.x,q.z,'office')&&serve(q))return q;}return null;}
function hcVira(a,alvo,passo){const d=Math.atan2(Math.sin(alvo-a),Math.cos(alvo-a));return Math.abs(d)<=passo?alvo:a+Math.sign(d)*passo;}
function hcRotaCerta(w,alvo,novo=false,reta=true){
 if(walkerGoal(w,alvo,{force:true}))return alvo;
 const A={x:w.anchor.x,z:w.anchor.z},e0=hcPatamar();let n=0;
 const rota=(a,b)=>n++<16?route(a,b,'office'):null,vai=(q,cam,fim)=>{if(q&&novo){w.anchor.x=q.x;w.anchor.z=q.z;q=null;}
  w.failed=false;w.path=q?[{x:q.x,z:q.z},...cam]:cam;w.goal={x:fim.x,z:fim.z};w.planned={...w.goal};w.planClock=w.clock;if(q)w.atravessarAte=w.clock+Math.hypot(q.x-A.x,q.z-A.z)/.5+1.2;return fim;};
 const fim=free(alvo.x,alvo.z,'office')&&rota(e0,alvo)?alvo:hcAneis(alvo,1.8,q=>!hcCruzaParede(alvo,q)&&!!rota(e0,q));
 if(fim){n=0;const f=fim===alvo?alvo:{...alvo,x:fim.x,z:fim.z};let c=rota(A,fim);if(c)return vai(null,c,f);
  for(const parede of [false,true]){n=-30;const q=hcAneis(A,2.6,q=>(parede||!hcCruzaParede(A,q))&&!!(c=rota(q,fim)));if(q)return vai(q,c,f);}}
 if(!reta)return null;hcOfficeRetas.push([w.name,+A.x.toFixed(2),+A.z.toFixed(2),+alvo.x.toFixed(2),+alvo.z.toFixed(2),currentFloor,!!fim]);if(hcOfficeRetas.length>30)hcOfficeRetas.shift();return vai(novo?alvo:{x:alvo.x,z:alvo.z},[],alvo);}
function hcPatamar(){const E=currentFloor===0?stairGround:stairUpper;return free(E.x,E.z,'office')?E:hcAneis(E,2.1,()=>true)||E;}
const hcOfficeRetas=[];let hcAndarVisto=0;
"""

PASSO_ANDAR = r"""  if(!v.alvo){const q=hcRotaCerta(w,p.para,novo);if(q!==p.para)p.para=q;v.alvo=true;v.vira=null;v.anchor={x:w.anchor.x,z:w.anchor.z,angle:w.anchor.angle};}   /* [1.7.0] #6 sempre a pé */
  if(v.vira!=null){w.anchor.angle=hcVira(w.anchor.angle,v.vira,6*dt);v.anchor.angle=w.anchor.angle;pose('idle');if(w.anchor.angle===v.vira){v.vira=null;proximo();}return;}
  const passo=walkerStep(w,dt);v.anchor={x:w.anchor.x,z:w.anchor.z,angle:w.anchor.angle};pose(passo.clip,passo.time!=null?{time:passo.time}:{});
  if(v.t>90){v.t=0;v.voltas=(v.voltas||0)+1;if(v.voltas>1){w.path=[{x:p.para.x,z:p.para.z}];w.goal={x:p.para.x,z:p.para.z};w.atravessarAte=w.clock+60;}else v.alvo=false;return;}
  if(passo.arrived||(v.t>1.5&&!(w.speed>.05)&&Math.hypot(p.para.x-w.anchor.x,p.para.z-w.anchor.z)<.6)){const a=p.para.angle!==undefined?p.para.angle:['acao','assentar'].includes(v.passos[v.k+1]?.f)&&v.passos[v.k+1].lugar.ang!=null?v.passos[v.k+1].lugar.ang:null;if(a!=null)v.vira=a;else proximo();}"""

NOVO = r""" const novo=visivel&&!v.vis;v.vis=visivel;
 if(visivel&&v.pe.sem&&v.andarMesa===currentFloor){const la=novo&&Math.hypot(w.anchor.x-v.pe.x,w.anchor.z-v.pe.z)<.05;Object.assign(v.pe,{sem:false},vidaEmPe(n,currentFloor));if(novo&&p.f==='sentar'&&v.ini)Object.assign(v.ini,{x:v.pe.x,z:v.pe.z});if(la){w.anchor.x=v.pe.x;w.anchor.z=v.pe.z;if(p.f==='andar')v.anchor={...v.anchor,x:v.pe.x,z:v.pe.z};}}
 if(novo){v.alvo=false;v.vira=null;w.path=[];   /* [1.7.0] #6 acabou de aparecer: confere os pontos marcados sem ver o andar */
  if(p.f==='acao'&&!VIDA_TIPOS[p.lugar.tipo]?.oculto&&!p.lugar.seat&&!free(v.anchor.x,v.anchor.z,'office')){const q=hcAneis(v.anchor,1.8,q=>!hcCruzaParede(v.anchor,q));if(q){w.anchor.x=q.x;w.anchor.z=q.z;v.anchor={...v.anchor,x:q.x,z:q.z};}}}
"""

SENTAR = r"""  if(v.t-dt<=0||!v.ini)v.ini=p.f==='sentar'?{x:w.anchor.x,z:w.anchor.z,angle:w.anchor.angle}:null;
  const de=v.mesa,para=v.ini||v.pe,D=Math.max(1.1,Math.hypot(para.x-de.x,para.z-de.z)/1.1),x=Math.min(1,v.t/D),s=x*x*(3-2*x),u=p.f==='levantar'?s:1-s;   /* [1.7.0] #6 começa de onde a pessoa está */
  v.anchor={x:de.x+(para.x-de.x)*u,y:(de.y||0)*(1-u),z:de.z+(para.z-de.z)*u,angle:v.ini?hcVira(v.ini.angle,de.angle,x*2*Math.PI):de.angle};"""


def aplicar(h):
    def t(a, b, nome, n=1):
        nonlocal h; h = hcmod.trocar(h, a, b, '#6 ' + nome, n)
    t("function walkerCreate(anchor,opcoes={}){", ROTA + "function walkerCreate(anchor,opcoes={}){", 'rota certa')
    # ponto em pé: marca quando não foi conferido
    t("function vidaEmPe(n){const p=n.placement,a=p.angle||0,F=(n.floor||0)===currentFloor;", "function vidaEmPe(n,noAndar=n.floor||0){const p=n.placement,a=p.angle||0,F=noAndar===currentFloor;", 'em pé')
    t(" if(!F)return {...fixos[0],angle:a};", " if(!F)return {...fixos[0],angle:a,sem:true};", 'em pé sem conferir')
    t(""" if(!achou)achou=fixos.find(q=>free(q.x,q.z,'office')&&!hcCruzaParede(p,q))||""", """ if(!achou){const L=[];for(let r=.4;r<=2.6;r+=.1)for(let k=0;k<20;k++){const q={x:p.x+r*Math.cos(k*Math.PI/10),z:p.z+r*Math.sin(k*Math.PI/10)};if(!free(q.x,q.z,'office')||hcCruzaParede(p,q))continue;let preso=0;for(let s=.3;s<r;s+=.1)if(!free(p.x+(q.x-p.x)*s/r,p.z+(q.z-p.z)*s/r,'office'))preso+=.1;L.push({q,n:preso+r*.3});}
  achou=L.sort((a,b)=>a.n-b.n).slice(0,24).find(l=>route(l.q,escada,'office')||route(l.q,hcPatamar(),'office'))?.q;}   /* [1.7.0] #6 mesa apertada: o lado que raspa menos, mas com caminho */
""" + """ if(!achou)achou=fixos.find(q=>free(q.x,q.z,'office')&&!hcCruzaParede(p,q))||""", 'mesa apertada')
    # virada do dia e integração
    t("function vidaVoltarTodos(){for(const [nome,v] of VIDA.ativos){v.n.floor=v.andarMesa;officePoses.delete(nome);if(v.lugar?.colega)npcGestos.delete(v.lugar.colega);}VIDA.ativos.clear();}",
      "function vidaVoltarTodos(ficaVisivel=false){for(const [nome,v] of [...VIDA.ativos]){if(ficaVisivel&&(v.n.floor||0)===currentFloor)continue;v.n.floor=v.andarMesa;officePoses.delete(nome);if(v.lugar?.colega)npcGestos.delete(v.lugar.colega);VIDA.ativos.delete(nome);}}\n"
      "/* [1.7.0] #6 quem estava em pé por outro motivo (Renata, na integração) volta a pé e senta */\n"
      "function vidaVoltar(nome,w){const n=officeNpc(nome);if(!n||VIDA.ativos.has(nome))return false;const pe=vidaEmPe(n);w.max=1.25;w.blocked=0;VIDA.ativos.set(nome,{n,passos:[{f:'andar',para:pe},{f:'sentar'}],k:0,t:0,clipT:0,andarMesa:n.floor||0,pe,mesa:vidaMesa(n),w,alvo:false,anchor:{...w.anchor},lugar:{tipo:'mesa',andar:n.floor||0},vis:true});VIDA.ultimo.set(nome,gestoRelogio);return true;}", 'voltar')
    t(" if(editState.on||!rotinaDiarista.pronto){if(VIDA.ativos.size)vidaVoltarTodos();return;}", " if(editState.on){if(VIDA.ativos.size)vidaVoltarTodos();return;}\n if(!rotinaDiarista.pronto){for(const [,v] of [...VIDA.ativos])vidaPasso(v,dt);return;}", 'antes de começar')
    t("if(VIDA.dia!==-1)vidaVoltarTodos();VIDA.dia=ctx.dia;", "if(VIDA.dia!==-1)vidaVoltarTodos(true);VIDA.dia=ctx.dia;", 'novo dia')
    # passo
    t(" const proximo=()=>{v.k++;v.t=0;v.clipT=0;v.alvo=false;if(v.k>=v.passos.length){officePoses.delete(n.name);VIDA.ativos.delete(n.name);}};\n",
      " const proximo=()=>{v.k++;v.t=0;v.clipT=0;v.alvo=false;v.voltas=0;if(v.k>=v.passos.length){officePoses.delete(n.name);VIDA.ativos.delete(n.name);}};\n" + NOVO, 'apareceu')
    t("  const D=1.1,x=Math.min(1,v.t/D),s=x*x*(3-2*x),u=p.f==='levantar'?s:1-s,de=v.mesa,para=v.pe;\n  v.anchor={x:de.x+(para.x-de.x)*u,y:(de.y||0)*(1-u),z:de.z+(para.z-de.z)*u,angle:de.angle};", SENTAR, 'sentar')
    t("a=(L.ang||0),de={x:L.x,z:L.z},para=L.seat;", "a=(L.ang||0),de=v.iniS=!p.sai&&v.t-dt<=0?{...w.anchor}:v.iniS||{x:L.x,z:L.z,angle:a},para=L.seat;", 'sofá de onde está')
    t("z:de.z+(para.z-de.z)*u,angle:a};", "z:de.z+(para.z-de.z)*u,angle:p.sai?a:hcVira(de.angle,a,x*4*Math.PI)};", 'sofá giro')
    t("w.anchor.x=q.x;w.anchor.z=q.z;w.path=[];v.anchor={x:q.x,z:q.z,angle:w.anchor.angle};proximo();return;}", "w.anchor.x=q.x;w.anchor.z=q.z;w.path=[];v.anchor={x:q.x,z:q.z,angle:w.anchor.angle};pose('idle');v.vis=p.para===currentFloor;proximo();return;}", 'escada')
    i = "  if(!v.alvo){if(!walkerGoal(w,p.para,{force:true})){w.anchor.x=p.para.x;"
    def passo(tx):
        a = tx.index(i); fim = "v.anchor.angle=w.anchor.angle;proximo();}"; b = tx.index(fim, a) + len(fim)
        return tx[:a] + hcmod.bruto(PASSO_ANDAR) + tx[b:]   # o motor é script comum, fora das camadas
    h = hcmod.editar(h, i, passo, '#6 andar')
    # Lourdes
    t("  if(!r.alvo){if(!walkerGoal(w,destino,{force:true})){limpezaPulou(r,n);return;}r.alvo=true;}", "  if(!r.alvo){r.giro=null;if(!hcRotaCerta(w,destino,r.surgiu,r.fase!=='andar')){r.surgiu=false;limpezaPulou(r,n);return;}r.surgiu=false;r.alvo=true;}", 'Lourdes rota')
    t(" if(!r.visivel){r.visivel=true;r.alvo=false;w.path=[];}", " if(!r.visivel){r.visivel=r.surgiu=true;r.alvo=false;w.path=[];}", 'Lourdes apareceu')
    t("if(r.fase==='andar'){if(p.giro!==undefined)w.anchor.angle=p.giro*Math.PI/180;r.fase='acao';return;}\n if(r.fase==='trilho')", "if(r.fase==='andar'){r.giro=p.giro!==undefined?p.giro*Math.PI/180:null;r.fase='acao';return;}\n if(r.fase==='trilho')", 'Lourdes giro')
    t(" pose(actor.clips[p.acao]?p.acao:'idle');", " if(r.giro!=null){w.anchor.angle=hcVira(w.anchor.angle,r.giro,5*dt);if(w.anchor.angle===r.giro)r.giro=null;}\n pose(actor.clips[p.acao]?p.acao:'idle');", 'Lourdes vira')
    t(" w.anchor.x=q.x;w.anchor.z=q.z;w.path=[];r.alvo=false;r.t=0;r.clipT=0;}", " w.anchor.x=q.x;w.anchor.z=q.z;w.path=[];r.alvo=false;r.t=0;r.clipT=0;r.surgiu=true;officePoses.set('Diarista',{anchor:{...w.anchor},clip:'idle',time:0});}", 'Lourdes escada')
    # chegou ao outro andar: confere todos antes de desenhar
    t("tickFloorTransition(dt);updateView(dt);", "tickFloorTransition(dt);if(currentFloor!==hcAndarVisto){hcAndarVisto=currentFloor;rotinaDiaristaTick(0);vidaTick(0);}updateView(dt);", 'andar novo')
    t("vida:{estado:()=>", "vida:{voltar:(nome,w)=>vidaVoltar(nome,w),retas:()=>hcOfficeRetas,estado:()=>", 'api')
    t("return v?{tipo:v.lugar.tipo,", "return v&&v.lugar.tipo!=='mesa'?{tipo:v.lugar.tipo,", 'fora')
    # Renata, depois da integração
    t(" let alvo=null;\n for(const raio of [.7,1,1.3]){", " if(o.vida?.voltar?.('Renata',w))return;   /* [1.7.0] #6 volta a pé e senta */\n let alvo=null;\n for(const raio of [.7,1,1.3]){", 'Renata')
    return h
