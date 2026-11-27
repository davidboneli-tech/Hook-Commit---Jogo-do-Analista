"""Correções da 1.1.3 (rotinas dos NPCs e clique na vitrine) sobre a 1.1.2.
uso: python patch113.py entrada.html saida.html"""
import sys, re, base64
src, dst = sys.argv[1:3]
h = open(src, encoding='utf-8').read()
def troca(a, b, n=1):
    global h
    c = h.count(a); assert c == n, (c, a[:100]); h = h.replace(a, b)

# 1. LEVANTAR DA MESA: o ponto em pé precisa ser livre E ter caminho até a escada
#    (Patrícia, Renata e Recepcionista ficavam presas entre os móveis e o jogo "pulava" o NPC até o destino)
troca("function vidaEmPe(n){const p=n.placement,a=p.angle||0,F=(n.floor||0)===currentFloor;for(const [lx,lz] of [[.62,-.15],[-.62,-.15],[0,-.85],[.75,-.5],[-.75,-.5]]){const q={x:p.x+Math.cos(a)*lx+Math.sin(a)*lz,z:p.z-Math.sin(a)*lx+Math.cos(a)*lz};if(!F||free(q.x,q.z,'office'))return {...q,angle:a};}return {x:p.x-Math.sin(a)*.8,z:p.z-Math.cos(a)*.8,angle:a};}",
"""/* [1.1.3] ponto em pé ao lado da mesa: livre e COM CAMINHO até a escada do andar. Primeiro os 5 lados de sempre;
   se nenhum servir, procura em anéis de 0,6 a 2,2 m (guardado por NPC + posição da mesa, para não recalcular). */
const VIDA_EMPE=new Map();
function vidaEmPe(n){const p=n.placement,a=p.angle||0,F=(n.floor||0)===currentFloor;
 const fixos=[[.62,-.15],[-.62,-.15],[0,-.85],[.75,-.5],[-.75,-.5]].map(([lx,lz])=>({x:p.x+Math.cos(a)*lx+Math.sin(a)*lz,z:p.z-Math.sin(a)*lx+Math.cos(a)*lz}));
 if(!F)return {...fixos[0],angle:a};
 const chave=n.name+'|'+p.x.toFixed(2)+'|'+p.z.toFixed(2)+'|'+currentFloor;if(VIDA_EMPE.has(chave))return {...VIDA_EMPE.get(chave),angle:a};
 const escada=currentFloor===0?stairGround:stairUpper,serve=q=>free(q.x,q.z,'office')&&route(q,escada,'office');
 let achou=fixos.find(serve);
 if(!achou){let melhor=null;for(let r=.6;r<=2.2&&!melhor;r+=.15)for(let k=0;k<20;k++){const q={x:p.x+r*Math.cos(k*Math.PI/10),z:p.z+r*Math.sin(k*Math.PI/10)};if(serve(q)){melhor=q;break;}}achou=melhor;}
 if(!achou)achou=fixos.find(q=>free(q.x,q.z,'office'))||{x:p.x-Math.sin(a)*.8,z:p.z-Math.cos(a)*.8};
 VIDA_EMPE.set(chave,{x:achou.x,z:achou.z});return {...achou,angle:a};}""")
troca("VIDA.dia=ctx.dia;VIDA.lugares=[null,null];}", "VIDA.dia=ctx.dia;VIDA.lugares=[null,null];VIDA_EMPE.clear();}")

# 2. DESTINO leva nome e sexo (banheiro por sexo; estante do Sérgio)
troca(" return idLugar?{tipo,andar:quer,id:idLugar}:{tipo,andar:quer};}",
      " const quem={nome,sexo:n.appearance?.sex==='female'?'female':'male'};   /* [1.1.3] para banheiro por sexo e estante do Sérgio */\n return idLugar?{tipo,andar:quer,id:idLugar,...quem}:{tipo,andar:quer,...quem};}")
troca("let op=L.filter(l=>l.tipo===(d.tipo==='servidor_botao'?'servidor':d.tipo)&&(d.id?l.id===d.id:l.id!=='arnaldo'));",
      "let op=L.filter(l=>l.tipo===(d.tipo==='servidor_botao'?'servidor':d.tipo)&&(d.id?l.id===d.id:l.id!=='arnaldo'));\n"
      " /* [1.1.3] banheiro: feminino e masculino pelo sexo do NPC (feminino fica à esquerda, x < 15,8); no 2º andar o banheiro perto da copa (x < 2) é só do Sr. Arnaldo, e ele usa o dele */\n"
      " if(d.tipo==='banheiro'){const exclusivo=l=>l.andar===1&&l.x<2;op=d.nome==='Arnaldo'&&d.andar===1?op.filter(exclusivo):op.filter(l=>!exclusivo(l)&&((l.x<15.8)===(d.sexo==='female')));}\n"
      " /* [1.1.3] o Sérgio procura livro na estante do almoxarifado (térreo, x < 2,9 e z > 9,8), não na prateleira da recepção */\n"
      " if(d.tipo==='estante'&&d.nome==='Sérgio'&&d.andar===0){const alm=op.filter(l=>l.x<2.9&&l.z>9.8);if(alm.length)op=alm;}")

# 3. PONTO NA FRENTE DO MÓVEL (arquivo, xerox, impressora, estante, máquina de lanches, bebedouro...):
#    a uma distância da BORDA (meia largura + 0,40 m), do lado oposto à parede; o NPC olha para o centro do móvel
troca("function vidaLugares(andar){",
"""/* [1.1.3] onde ficar em pé para usar um móvel: testa os 4 lados (eixos do próprio móvel), a 0,40 m da borda;
   prefere o lado cujo oposto está bloqueado (costas do móvel na parede) e que tem caminho até a escada */
function vidaFrente(p,escada){const r=p.rot||0,s=Math.sin(r),c=Math.cos(r),b=p.b0||[-.3,-.3,.3,.3],hw=(b[2]-b[0])/2*(p.sx||1),hd=(b[3]-b[1])/2*(p.sz||1),cx=p.cx+p.dx,cz=p.cz+p.dz;
 const lados=[[s,c,hd],[-s,-c,hd],[c,-s,hw],[-c,s,hw]];let melhor=null,nota=-1;
 for(const [ux,uz,meio] of lados){const q={x:cx+ux*(meio+.40),z:cz+uz*(meio+.40)};if(!free(q.x,q.z,'office')||!route(escada,q,'office'))continue;
  const atras={x:cx-ux*(meio+.30),z:cz-uz*(meio+.30)},pt=(free(atras.x,atras.z,'office')?0:2)+(meio===hd?1:0);if(pt>nota){nota=pt;melhor=q;}}
 return melhor;}
function vidaLugares(andar){""")
troca("const cx=p.cx+p.dx,cz=p.cz+p.dz,q=vidaPontoPerto(cx,cz,.45,1.25,escada);",
      "const cx=p.cx+p.dx,cz=p.cz+p.dz,q=vidaFrente(p,escada)||vidaPontoPerto(cx,cz,.45,1.25,escada);   /* [1.1.3] na frente do móvel */")

# 4. PEGAR ANTES DE BEBER: no café e no bebedouro, o NPC primeiro estica o braço (pegar o copo / apertar), depois bebe
troca(" cafe:{clip:'drink_pe',som:'cafeteira',espera:[10,16],objeto:'asset-208'},",
      " cafe:{clip:'drink_pe',som:'cafeteira',espera:[12,18],objeto:'asset-208',pegar:2.2},   /* [1.1.3] pegar = segundos do movimento de pegar antes de beber */")
troca(" bebedouro:{clip:'drink_pe',som:'bebedouro',espera:[6,10],objeto:'new39-2'},",
      " bebedouro:{clip:'drink_pe',som:'bebedouro',espera:[8,12],objeto:'new39-2',pegar:2.2},")
troca("  else pose(T.clip||'idle',{objeto:T.objeto,...(T.sentado?{time:v.clipT%6}:{})});",
      "  else if(T.pegar&&v.t<T.pegar)pose('reach');   /* [1.1.3] pegando o copo/água, ainda sem o copo na mão */\n"
      "  else pose(T.clip||'idle',{objeto:T.objeto,...(T.sentado?{time:v.clipT%6}:T.pegar?{time:v.clipT-T.pegar}:{})});")

# 5. CLIQUE: objeto sob o mouse (vitrine e outros) vem antes da "cabeça de NPC mais próxima"
mods = list(re.finditer(r'<script type="module" src="data:text/javascript;base64,([^"]+)"', h))
achou = False
for m in mods:
    t = base64.b64decode(m.group(1)).decode('utf-8')
    a = "for(const anchor of root.hcSaveWorld.anchors()){const dist=Math.hypot(anchor.point.x-p.x,anchor.point.y-p.y);if(dist<d){closest=anchor;d=dist;}}"
    if a in t:
        assert t.count(a) == 1
        t = t.replace(a, "{const al0=root.hcAura?.alvoEm?.(p.x,p.y);if(al0&&al0.tipo==='objeto'&&al0.nome!=='Porta'){e.preventDefault();e.stopImmediatePropagation();if(al0.nome==='Vitrine')abrirVitrine();else if(al0.pos)usarObjetoAura(al0);return;}}   // [1.1.3] objeto sob o clique tem prioridade sobre a cabeça do NPC mais próximo\n  " + a)
        novo = base64.b64encode(t.encode('utf-8')).decode()
        h = h[:m.start(1)] + novo + h[m.end(1):]
        achou = True; break
assert achou, 'clique da campanha não encontrado'
# sem o gancho de teste das portas no advance (só existia para os testes da 1.1.2)
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h))
