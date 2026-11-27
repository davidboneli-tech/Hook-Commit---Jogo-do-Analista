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
    # destino forçado e lugar exato
    h = t(h, "function vidaDestino(n){const ctx=VIDA.ctx||{},nome=n.name,andar=n.floor||0;",
          "function vidaDestino(n){if(root.hceVidaForca?.nome===n.name){const f=root.hceVidaForca;root.hceVidaForca=null;return f.d;}   /* [vida] teste do editor */\n const ctx=VIDA.ctx||{},nome=n.name,andar=n.floor||0;", 'destino')
    h = t(h, "function vidaLugarDe(d,origem){", "function vidaLugarDe(d,origem){if(d.lugar)return {...d.lugar};   /* [vida] lugar exato */\n", 'lugarDe')
    # ajustes do David nos lugares
    h = t(h, "for(const f of VIDA_FIXOS){if(f.andar!==andar)continue;", "for(const f of VIDA_FIXOS){if(f.andar!==andar||f.off)continue;", 'fixos off')
    h = t(h, "VIDA.lugares[andar]=L;return L;}",
          "const AJ=root.hcVidaAjustes?.moveis||{};for(let i=L.length-1;i>=0;i--){const aj=L[i].nome&&AJ[L[i].nome+'|'+L[i].tipo];if(!aj)continue;if(aj.off){L.splice(i,1);continue;}if(aj.x!=null){L[i].x=aj.x;L[i].z=aj.z;}if(aj.ang!=null)L[i].ang=aj.ang*Math.PI/180;}   /* [vida] pontos mudados no editor */\n VIDA.lugares[andar]=L;return L;}", 'ajustes')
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
    return h


def patch_editor(h):
    t = _troca
    h = t(h, "function vidaTick(dt){\n if(editState.on||!rotinaDiarista.pronto){",
          "function vidaTick(dt){VIDA.tickT=performance.now();const hceT=editState.on&&root.hceVidaTeste;   /* [editor] teste da aba Vida */\n if((editState.on&&!hceT)||(!hceT&&!rotinaDiarista.pronto)){", 'tick edit')
    h = t(h, "VIDA.fila-=dt;if(VIDA.fila<=0){", "const hceLivre=!editState.on||root.hceVidaTeste==='todos';if(hceLivre)VIDA.fila-=dt;if(hceLivre&&VIDA.fila<=0){", 'fila')
    h = t(h, "if(!editState.on&&officePose){", "if((!editState.on||root.hceVidaTeste)&&officePose){", 'pose no editor')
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
    k = h.index('function desenharVida(){')
    return h[:k] + EXP + h[k:]
