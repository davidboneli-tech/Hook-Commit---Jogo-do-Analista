"""1.2.0 — computador novo (parte 1): área de trabalho, janelas e barra de baixo.
uso: python patch120.py entrada.html saida.html   (desk.css e desk.js ficam na mesma pasta deste script)"""
import sys, re, base64, os
src, dst = sys.argv[1:3]
aqui = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(aqui, 'tema.css'), encoding='utf-8').read() + '\n' + open(os.path.join(aqui, 'desk.css'), encoding='utf-8').read()
js = open(os.path.join(aqui, 'desk.js'), encoding='utf-8').read()
# parte 2: editor estilo VS Code (se existir)
if os.path.exists(os.path.join(aqui, 'editor.css')):
    css += '\n' + open(os.path.join(aqui, 'editor.css'), encoding='utf-8').read()
    js += '\n' + open(os.path.join(aqui, 'editor.js'), encoding='utf-8').read()
h = open(src, encoding='utf-8').read()

# 1. página da estação (bloco hcd-pagina-estacao_de_trabalho): CSS + JS da área de trabalho no fim do <body>
m = re.search(r'(<script type="application/octet-stream" id="hcd-pagina-estacao_de_trabalho">)([^<]*)(</script>)', h)
assert m, 'estação não encontrada'
est = base64.b64decode(m.group(2)).decode('utf-8')
assert 'hc-desk-v120' not in est
i = est.rfind('</body>'); assert i > 0
est = est[:i] + '<style id="hc-desk-v120">\n' + css + '\n</style>\n<script>\n' + js + '\n</script>\n' + est[i:]
h = h[:m.start(2)] + base64.b64encode(est.encode('utf-8')).decode() + h[m.end(2):]

# 2. campanha: painel() e painelAcao() para a área de trabalho
PAINEL = r"""
/* [1.2.0] área de trabalho do computador: "O que fazer agora", nível e equipe do dia */
function painelComputador(){
 const nm=t=>String(t||'').replace(/\{jogador\}/g,name());
 const cargo=id=>content.elenco?.[id]?.funcao||'';
 const pessoa=id=>({quem:id,quemNome:actorName(id),foto:portraits[id]?.neutro||''});
 const tags=m=>{const t=[];if(m?.linguagem)t.push([m.linguagem==='sql'?'SQL':m.linguagem==='python'?'Python':m.linguagem,'b']);if(m?.canal)t.push([({zap:'veio do HookZap',pessoal:'pedido pessoal',email:'veio por e-mail'})[m.canal]||m.canal]);return t;};
 let agora;
 if(state.onboarding!=='ready'){agora={tipo:'integracao',titulo:'Integração · 3 passos',...pessoa('helena'),rotulo:'Primeiros passos com a Helena',texto:'Conheça a estação, a base de projetos e faça sua primeira entrega.',botao:'Abrir integração',tags:[['Primeiro dia','a']]};}
 else{
  const andamento=ORDEM.find(id=>state.missions[id]&&!state.missions[id].approved)||(state.activeMain&&!state.missions[state.activeMain]?.approved?state.activeMain:null);
  const e=!andamento&&exercicioDisponivel();
  const c=!andamento&&!e&&availableScene();
  if(andamento){const m=missionById.get(andamento),o=m?.owner||'helena';agora={tipo:'tarefa',id:andamento,titulo:m?.title||'Tarefa',...pessoa(o),rotulo:'Pedido de '+actorName(o)+(cargo(o)?' · '+cargo(o):''),texto:nm(m?.request),botao:'Continuar tarefa',tags:[['Em andamento','a'],...tags(m)]};}
  else if(e){const o=e.owner;agora={tipo:e.canal==='pessoal'?'pedido':'nova',id:e.id,titulo:e.title,...pessoa(o),rotulo:'Pedido de '+actorName(o)+(cargo(o)?' · '+cargo(o):''),texto:e.canal==='pessoal'?actorName(o)+' quer te passar um pedido pessoalmente.':nm(e.request),botao:e.canal==='pessoal'?'Ir até '+actorName(o).split(' ')[0]:'Abrir tarefa',tags:[['Novo','a'],...tags(e)]};}
  else if(c){const id=c.falas?.[0]?.personagem||'helena';agora={tipo:'cena',titulo:c.titulo,...pessoa(id),rotulo:'Conversa com '+actorName(id),texto:'Capítulo '+c.capitulo+' · '+c.local,botao:'Ir conversar',tags:[['História','a']]};}
  else agora={tipo:'livre',titulo:'Tudo em dia',...pessoa('helena'),rotulo:'Nenhum pedido esperando',texto:'Aproveite para conversar com a equipe ou revisar o manual.',botao:'Ver a equipe',tags:[]};
 }
 const r=rank(),pre={junior:'ex',pleno:'pl',senior:'sn'}[r]||'ex',doNivel=ORDEM.filter(id=>id.startsWith(pre));
 const nivel={rank:r,cargo:'Analista '+({junior:'júnior',pleno:'pleno',senior:'sênior'}[r]||'júnior'),feitas:doNivel.filter(id=>state.missions[id]?.approved).length,total:doNivel.length,proximo:{junior:'Analista pleno',pleno:'Analista sênior'}[r]||null};
 const reg=id=>{try{return ({recem:'recém-chegado',colega:'colega',parceiro:'parceiro'})[registro(state,id,r)]||'';}catch{return '';}};
 const equipe=Object.keys(content.elenco||{}).filter(id=>id!=='jogador'&&portraits[id]?.neutro&&NPC_KEYS[id]).map((id,i)=>({id,i,af:Number(state.afinidade?.[id])||0}))
  .sort((a,b)=>b.af-a.af||a.i-b.i).slice(0,5).map(({id,af})=>({id,nome:actorName(id),foto:portraits[id].neutro,af,pontos:Math.max(1,Math.min(6,1+Math.floor(af/20))),registro:reg(id)}));
 return {agora,nivel,equipe,conquistas:[...(state.conquistas||[])],entregues:Object.values(state.missions||{}).filter(m=>m?.approved).length};
}
function painelAcao(){
 const a=painelComputador().agora;
 if(a.tipo==='tarefa'){selectedMission=a.id;return 'tasks';}
 if(a.tipo==='nova'||a.tipo==='integracao')return 'tasks';
 if(a.tipo==='livre')return 'team';
 if(a.tipo==='pedido'){const e=exercicioDisponivel();if(!e)return 'tasks';fecharComputador();setTimeout(()=>travelTo(e.owner,()=>speak(e.conversa.map(l=>({...l})),{title:'Pedido de '+actorName(e.owner),onfinish:()=>aceitarExercicio(e)})),250);return null;}
 if(a.tipo==='cena'){const c=availableScene();if(!c)return 'tasks';fecharComputador();setTimeout(()=>sceneCard(c),250);return null;}
 return 'tasks';
}
root.hcCampaign.painel=painelComputador;root.hcCampaign.painelAcao=painelAcao;
"""
ANCORA = "\n notify:toast\n};"
achou = False
for mm in re.finditer(r'<script type="module" src="data:text/javascript;base64,([^"]+)"', h):
    t = base64.b64decode(mm.group(1)).decode('utf-8')
    if 'root.hcCampaign={arrumou' in t:
        assert t.count(ANCORA) == 1, t.count(ANCORA)
        t = t.replace(ANCORA, ANCORA + PAINEL)
        h = h[:mm.start(1)] + base64.b64encode(t.encode('utf-8')).decode() + h[mm.end(1):]
        achou = True; break
assert achou, 'campanha não encontrada'

# 3. moldura de fora: some a barra antiga ("Estação de trabalho"); o computador ocupa a tela toda
OUT = '<style id="hc-desk-outer-v120">.hc-computer-overlay{inset:0!important;border:0!important;border-radius:0!important;box-shadow:none!important}.hc-computer-bar{display:none!important}</style>'
assert h.count('</head>') == 1
h = h.replace('</head>', OUT + '</head>')
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h))
