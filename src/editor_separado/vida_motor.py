"""Parte 3 do editor (VIDA): mudanças no motor de rotinas dos NPCs.
- patch_motor(h): vale para o jogo e para o editor.
    * rotina encadeada: VIDA_TIPOS[tipo].acoes = [{nome, clip, min, max, objeto}] vira vários passos no lugar
      (ex.: abrir gaveta → procurar → fechar). Sem "acoes", o jogo faz como antes (um passo só).
    * ajustes do David por lugar: root.hcVidaAjustes.moveis["nome_do_movel|tipo"] = {x, z, ang (graus)} ou {off: true};
      ponto fixo com off: true some.
    * destino forçado (teste do editor): root.hceVidaForca = {nome, d}.
- patch_editor(h): só no editor. Deixa testar com o modo de edição ligado e expõe root.hceVida."""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


def _troca_todas(h, a, b, nome):
    assert h.count(a) >= 1, (nome, a[:90])
    return h.replace(a, b)


def patch_motor(h):
    t = _troca
    # [1.4.0] conversa entre colegas com os gestos novos (concordar, feliz, olhar): quem foi até a mesa fala e gesticula
    h = t(h, "colega:{clip:'fala_pe',espera:[12,20]}",
          "colega:{clip:'fala_pe',espera:[12,20],acoes:[{clip:'fala_pe',min:4,max:6},{clip:'concordar',min:1.6},{clip:'fala_pe',min:3,max:5},{clip:'feliz',min:2.75},{clip:'fala_pe',min:3,max:4},{clip:'olhar',min:1.8}]}", 'conversa com gestos')
    # [1.4.0] o colega sentado também gesticula: enquanto quem veio fala, ele faz o "sim" (uma vez); quando quem veio gesticula, ele fala
    h = t(h, "if(p.lugar.colega){const c=officeNpc(p.lugar.colega);if(c&&!VIDA.ativos.has(c.name)&&!npcGestos.has(c.name))npcGestos.set(c.name,{tipo:'fala',repete:true,olhar:false,t0:gestoRelogio,vida:true});}}",
          "}\n  if(v.t-dt<=0&&p.lugar.colega){const c=officeNpc(p.lugar.colega),g0=c&&npcGestos.get(c.name);if(c&&!VIDA.ativos.has(c.name)&&(!g0||g0.vida)){const ouve=(p.clip||T.clip)==='fala_pe';npcGestos.set(c.name,{tipo:ouve?'sim':'fala',repete:!ouve,olhar:false,t0:gestoRelogio,vida:true});}}   /* [1.4.0] colega sentado: sim enquanto ouve, fala enquanto o outro gesticula */", 'colega gesticula')
    # destino forçado e lugar exato
    h = t(h, "function vidaDestino(n){const ctx=VIDA.ctx||{},nome=n.name,andar=n.floor||0;",
          "function vidaDestino(n){if(root.hceVidaForca?.nome===n.name){const f=root.hceVidaForca;root.hceVidaForca=null;return f.d;}   /* [vida] teste do editor */\n const ctx=VIDA.ctx||{},nome=n.name,andar=n.floor||0;", 'destino')
    h = t(h, "function vidaLugarDe(d,origem){", "function vidaLugarDe(d,origem){if(d.lugar)return {...d.lugar};   /* [vida] lugar exato */\n", 'lugarDe')
    # ajustes do David nos lugares
    h = t(h, "for(const f of VIDA_FIXOS){if(f.andar!==andar)continue;", "for(const f of VIDA_FIXOS){if(f.andar!==andar||f.off)continue;", 'fixos off')
    h = t(h, "VIDA.lugares[andar]=L;return L;}",
          "const AJ=root.hcVidaAjustes?.moveis||{};for(let i=L.length-1;i>=0;i--){const aj=L[i].nome&&AJ[L[i].nome+'|'+L[i].tipo];if(!aj)continue;if(aj.off){L.splice(i,1);continue;}if(aj.x!=null){L[i].x=aj.x;L[i].z=aj.z;}if(aj.ang!=null)L[i].ang=aj.ang*Math.PI/180;if(aj.quem)L[i].quem=aj.quem;}   /* [vida] pontos mudados no editor (v34: quem pode usar) */\n VIDA.lugares[andar]=L;return L;}", 'ajustes')
    # v34 (05/12): cada ponto pode ter "quem pode usar" (lista de nomes; vazia = todos que têm o tipo na rotina)
    h = t(h, "let op=L.filter(l=>l.tipo===(d.tipo==='servidor_botao'?'servidor':d.tipo)&&(d.id?l.id===d.id:l.id!=='arnaldo'));",
          "let op=L.filter(l=>l.tipo===(d.tipo==='servidor_botao'?'servidor':d.tipo)&&(d.id?l.id===d.id:l.id!=='arnaldo'));op=op.filter(l=>!l.quem?.length||l.quem.includes(d.nome));   /* [vida v34] só quem pode usar o ponto */", 'quem pode usar')
    # rotina encadeada
    h = t(h, "// roteiro: levantar → (escada) → lugar → ação → (escada) → de volta → sentar\n",
          "// roteiro: levantar → (escada) → lugar → ação → (escada) → de volta → sentar\n"
          "/* [vida] ações no lugar: várias em fila (VIDA_TIPOS[tipo].acoes) ou uma só, como antes */\n"
          "function vidaAcoes(lugar){const T=VIDA_TIPOS[lugar.tipo]||{};if(Array.isArray(T.acoes)&&T.acoes.length&&!T.oculto&&!T.sentado)return T.acoes.map((a,k)=>({f:'acao',lugar,k,clip:a.clip||T.clip||'idle',objeto:a.objeto,dur:vidaAleatorio(+a.min||1,+(a.max??a.min)||+a.min||1)}));return [{f:'acao',lugar,dur:vidaAleatorio(...(T.espera||[8,12]))}];}\n", 'vidaAcoes')
    h = t(h, "{f:'acao',lugar,dur:vidaAleatorio(...(VIDA_TIPOS[lugar.tipo]?.espera||[8,12]))}", "...vidaAcoes(lugar)", 'passos')
    h = t(h, "const c=VIDA_TIPOS[lugar.tipo]?.clip;if(c)pre.carregar(c);",
          "for(const c of new Set([VIDA_TIPOS[lugar.tipo]?.clip,...(VIDA_TIPOS[lugar.tipo]?.acoes||[]).map(a=>a.clip)].filter(Boolean)))pre.carregar(c);", 'carregar clipes')
    h = t(h, "if(v.t-dt<=0){   /* chegou", "if(v.t-dt<=0&&!p.k){   /* chegou", 'chegou 1x')
    h = t(h, "else if(T.pegar&&v.t<T.pegar)pose('reach');",
          "else if(p.clip)pose(p.clip,{objeto:p.objeto!==undefined?(p.objeto||null):T.objeto});   /* [vida] passo da rotina encadeada */\n  else if(T.pegar&&v.t<T.pegar)pose('reach');", 'pose do passo')
    # mouse da mesa: o David escolhe no editor se ele se mexe (root.hcMouseParado = {nome: true})
    h = _troca_todas(h, 'translated(npc.mouseBase,npc.mouseMesh,.019*Math.sin(t*2*Math.PI/3)*npc.mix*(npc.mouseDirection||1),0,.013*Math.sin(t*2*Math.PI/2)*npc.mix*(npc.mouseDirection||1));', 'const hcMv=root.hcMouseParado?.[npc.name]?0:1;   /* [editor] mouse da mesa parado ou mexendo */\n translated(npc.mouseBase,npc.mouseMesh,.019*Math.sin(t*2*Math.PI/3)*npc.mix*(npc.mouseDirection||1)*hcMv,0,.013*Math.sin(t*2*Math.PI/2)*npc.mix*(npc.mouseDirection||1)*hcMv);', 'mouse')
    # [1.4.0] sofá (05/12, David: "essa animação de sentar no sofá tá feia"): sentar e levantar de verdade (Mixamo Stand To Sit / Sit To Stand,
    # clipes sofa_sit e sofa_rise de cada NPC); quem não tem o clipe continua com a mistura antiga
    h = t(h, 'const D=1.5,x=Math.min(1,v.t/D),s=x*x*(3-2*x),u=p.sai?1-s:s,L=p.lugar,',
          "const ck=p.sai?'sofa_rise':'sofa_sit',cs=v.csk===ck?v.cs:(v.csk=ck,v.cs=importedNpcModels.get(n.name)?.clips?.[ck]||null),D=cs?cs.duration:1.5,x=Math.min(1,v.t/D),s=x*x*(3-2*x),u=p.sai?1-s:s,L=p.lugar,", 'sofá 1')
    h = t(h, "officePoses.set(n.name,{anchor:{...v.anchor},clip:'typing',time:npcTime,mistura:{clip:'idle',time:0,w:1-u},vida:true});",
          "if(cs)officePoses.set(n.name,{anchor:{...v.anchor},clip:ck,time:Math.min(v.t,D-.01),vida:true});   /* [1.4.0] sentar/levantar de verdade (Stand To Sit / Sit To Stand) */\n  else officePoses.set(n.name,{anchor:{...v.anchor},clip:'typing',time:npcTime,mistura:{clip:'idle',time:0,w:1-u},vida:true});", 'sofá 2')
    h = t(h, 'const pre=importedNpcModels.get(n.name);if(pre?.carregar){',
          "const pre=importedNpcModels.get(n.name);if(pre?.carregar&&lugar.seat){pre.carregar('sofa_sit');pre.carregar('sofa_rise');}   /* [1.4.0] sofá */\n if(pre?.carregar){", 'sofá 3')
    # [1.4.0] passeio (05/12, David): várias bolinhas da Vida em sequência e depois a mesa; e a escada: parou perto do ponto = chegou
    h = t(h, 'for(const [d,p] of lista){if((r-=p)<=0){esc=d;break;}}',
          "for(const [d,p] of lista){if((r-=p)<=0){esc=d;break;}}\n if(esc.startsWith('passeio')){const e=lista.find(x=>x[0]===esc);return e&&e[2]?.length?{tipo:'passeio',andar,paradas:e[2],nome}:null;}   /* [1.4.0] passeio: várias paradas */", 'passeio 1')
    h = t(h, 'function vidaSair(n){const andar=n.floor||0,d=vidaDestino(n);if(!d)return false;',
          "function vidaPasseio(n,d){const andar=n.floor||0,pe=vidaEmPe(n),passos=[{f:'levantar'}],usados=[];let cur=andar,org={...pe,andar};   /* [1.4.0] passeio: café → sofá → vitrine… e volta para a mesa */\n for(const s of d.paradas||d.lugar?.paradas||[]){let l=null;\n  if(s.colega){const c=officeNpc(s.colega);if(!c||c.name===n.name||VIDA.ativos.has(c.name)||VIDA.ocupados.has(c.name))continue;l=vidaLugarDe({tipo:'colega',andar:c.floor||0,colega:c.name},org);}\n  else{const L=(vidaLugares(s.andar)||[]).filter(q=>q.tipo===s.tipo);l=L.find(q=>s.nome?q.nome===s.nome:(s.id?q.id===s.id:false))||L.find(q=>Math.hypot(q.x-s.x,q.z-s.z)<.6)||(s.x!=null?{...s}:null);}\n  if(!l)continue;if(l.andar!==cur){passos.push({f:'andar',para:cur===0?stairGround:stairUpper},{f:'escada',para:l.andar});cur=l.andar;}\n  passos.push({f:'andar',para:l},...(l.seat?[{f:'assentar',lugar:l}]:[]),...vidaAcoes(l),...(l.seat?[{f:'assentar',lugar:l,sai:true}]:[]));usados.push(l);org={x:l.x,z:l.z,andar:l.andar};}\n if(!usados.length)return false;\n if(cur!==andar)passos.push({f:'andar',para:cur===0?stairGround:stairUpper},{f:'escada',para:andar});\n passos.push({f:'andar',para:pe},{f:'sentar'});\n const v={n,passos,k:0,t:0,clipT:0,andarMesa:andar,pe,mesa:vidaMesa(n),w:walkerCreate(pe,{nome:n.name,velocidade:WALK.velocidade*vidaAleatorio(.82,.95)}),alvo:false,anchor:{...vidaMesa(n)},lugar:usados[0],passeio:usados};\n const pre=importedNpcModels.get(n.name);if(pre?.carregar){if(usados.some(l=>l.seat)){pre.carregar('sofa_sit');pre.carregar('sofa_rise');}for(const l of usados)for(const c of new Set([VIDA_TIPOS[l.tipo]?.clip,...(VIDA_TIPOS[l.tipo]?.acoes||[]).map(a=>a.clip)].filter(Boolean)))pre.carregar(c);}\n VIDA.ativos.set(n.name,v);VIDA.ultimo.set(n.name,gestoRelogio);return true;}\nfunction vidaSair(n){const andar=n.floor||0,d=vidaDestino(n);if(!d)return false;if(d.tipo==='passeio')return vidaPasseio(n,d);", 'passeio 2')
    h = t(h, 'if(passo.arrived||v.t>90){if(p.para.angle!==undefined)',
          'if(passo.arrived||v.t>90||(v.t>1.5&&!(w.speed>.05)&&Math.hypot(p.para.x-w.anchor.x,p.para.z-w.anchor.z)<.6)){if(p.para.angle!==undefined)', 'passeio 3')
    return h


def patch_editor(h):
    t = _troca
    h = t(h, "function vidaTick(dt){\n if(editState.on||!rotinaDiarista.pronto){",
          "function vidaTick(dt){VIDA.tickT=performance.now();const hceT=editState.on&&root.hceVidaTeste;   /* [editor] teste da aba Vida */\n if((editState.on&&!hceT)||(!hceT&&!rotinaDiarista.pronto)){", 'tick edit')
    h = t(h, "VIDA.fila-=dt;if(VIDA.fila<=0){", "const hceLivre=!editState.on||root.hceVidaTeste==='todos';if(hceLivre)VIDA.fila-=dt;if(hceLivre&&VIDA.fila<=0){", 'fila')
    h = t(h, "if(!editState.on&&officePose){", "if((!editState.on||root.hceVidaTeste)&&officePose){", 'pose no editor')
    h = t(h, "if(officePose.oculto)return true;}   /* [#105] oculto = dentro do banheiro */",
          "if(officePose.oculto)return true;}   /* [#105] oculto = dentro do banheiro */\n const hceB=editState.on&&!root.hceVidaTeste&&root.hceBoneco?.nome===npc.name?root.hceBoneco:null;if(hceB){anchor={x:hceB.x,z:hceB.z,angle:hceB.ang};clip=actor.clips[hceB.clip]?hceB.clip:'idle';time=Math.min(1.5,(actor.clips[clip]?.duration||3)*.4);}   /* [editor v33] boneco da aba Vida */", 'boneco')
    h = t(h, "function renderNpcs(){for(const npc of npcs){if((npc.floor||0)!==currentFloor)continue;",
          "function renderNpcs(){for(const npc of npcs){if((npc.floor||0)!==currentFloor&&!(editState.on&&root.hceBoneco?.nome===npc.name))continue;   /* [editor v35] o boneco aparece mesmo se a pessoa trabalha no outro andar */", 'boneco outro andar')
    # [1.4.0] no teste da aba Vida o editor mostra os gestos de conversa (o colega sentado: sim / fala)
    h = t(h, "let gestoSentado=false;{const g=!editState.on&&npcGestos.get(npc.name);", "let gestoSentado=false;{const g=(!editState.on||root.hceVidaTeste)&&npcGestos.get(npc.name);", 'gesto no teste')
    h = t(h, "{const g=!editState.on&&npcGestos.get(npc.name),ativo=", "{const g=(!editState.on||root.hceVidaTeste)&&npcGestos.get(npc.name),ativo=", 'giro no teste')
    EXP = """
/* [editor] aba Vida: lugares, destinos, rotinas e teste com o modo de edição ligado */
root.hcVidaAjustes=root.hcVidaAjustes||{moveis:{}};VIDA_FIXOS.forEach((f,i)=>f._k=i);
root.hceVida={TIPOS:VIDA_TIPOS,FIXOS:VIDA_FIXOS,PERFIS:VIDA_PERFIS,MOVEIS:VIDA_MOVEIS,
 lugares(a){VIDA.lugares=[null,null];VIDA_EMPE.clear();VIDA_FIXOS.forEach((f,i)=>f._k=i);return (a===currentFloor?vidaLugares(a):null)||[];},
 tick(dt){if(performance.now()-(VIDA.tickT||0)>120)vidaTick(dt);},
 sair(nome,lugar){const n=npcs.find(q=>q.name===nome);if(!n)return 'sem';if(VIDA.ativos.has(nome))return 'ocupado';root.hceVidaForca={nome,d:{tipo:lugar.tipo,andar:lugar.andar,lugar}};let ok=false;try{ok=vidaSair(n);}finally{root.hceVidaForca=null;}return ok?'ok':'falhou';},
 todos(){let k=0;for(const n of [...npcs].sort(()=>Math.random()-.5)){if(k>=3)break;if(n.name==='Diarista'||VIDA.ativos.has(n.name)||!importedNpcModels.get(n.name)?.clips?.walk)continue;try{if(vidaSair(n))k++;}catch{}}return k;},
 parar(){vidaVoltarTodos();VIDA.fila=3;},
 ativos:()=>[...VIDA.ativos.keys()],
 passo(nome){const v=VIDA.ativos.get(nome);if(!v)return null;const p=v.passos[v.k]||{};return {k:v.k,f:p.f,ak:p.k,total:v.passos.length,andar:v.n.floor||0};},
 andarAtual:()=>currentFloor,
 debug(nome){const v=VIDA.ativos.get(nome);if(!v)return null;const w=v.w;return {k:v.k,t:+v.t.toFixed(1),anchor:{x:+w.anchor.x.toFixed(2),z:+w.anchor.z.toFixed(2)},path:w.path.length,speed:+(w.speed||0).toFixed(2),blocked:+(w.blocked||0).toFixed(1),failed:!!w.failed,goal:w.goal,max:w.max,alvo:v.alvo,para:v.passos[v.k]?.para?{x:+v.passos[v.k].para.x.toFixed(2),z:+v.passos[v.k].para.z.toFixed(2)}:null};},
 livre:(x,z)=>{try{return free(x,z,'office');}catch{return true;}}};
"""
    # [v47] lugar da conversa: o jogo ignora pontos a 3 m ou mais da pessoa; o editor agora avisa e não deixa marcar
    h = _troca(h, "' (quadrado amarelo no chão)':'Sem ponto marcado: o jogo escolhe um lugar livre na sala do NPC.';}",
               "' (quadrado amarelo no chão)'+(Math.hypot(n.pontoConversa.x-n.placement.x,n.pontoConversa.z-n.placement.z)<3?'':' ⚠️ Longe demais: passa de 3 metros e o jogo ignora. Marque de novo, mais perto.'):'Sem ponto marcado: o jogo escolhe um lugar livre na sala do NPC.';}", 'v47 conversa 1')
    h = _troca(h, '  n.pontoConversa={x:+q.x.toFixed(3),z:+q.z.toFixed(3)};marcandoConversa=false;',
               "  {const dc=Math.hypot(q.x-n.placement.x,q.z-n.placement.z);if(dc>=3){flash('Longe demais: '+dc.toFixed(1).replace('.',',')+' m. Escolha um ponto a menos de 3 metros da pessoa.');return;}}   /* [v47] o jogo ignora pontos a 3 m ou mais */\n  n.pontoConversa={x:+q.x.toFixed(3),z:+q.z.toFixed(3)};marcandoConversa=false;", 'v47 conversa 2')
    k = h.index('function desenharVida(){')
    return h[:k] + EXP + h[k:]
