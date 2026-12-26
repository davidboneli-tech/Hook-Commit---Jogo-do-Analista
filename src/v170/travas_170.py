"""[1.7.0] Parte 1: o que trava ou atrapalha.
 #11 os pedidos do dia a dia não disputam as 2 vagas de tarefa extra; o aviso só aparece se registrou
 #29 a cafeteira da copa do seu Arnaldo é só dele; ninguém usa objeto através da parede
 #30 SQL com duas tabelas: ';' dentro de comentário ou de texto não corta o comando
 #39 o jogador não fica mais preso na quina do carrinho de limpeza (achado no teste da parte 1)
 #37 sem aviso no bebedouro, na cafeteira e no sofá"""
from hcmod import trocar


def aplicar(h):
    t = lambda a, b, n: trocar(h, a, b, n)
    # ---- #30 SQL
    h = t("""        _partes = [p for p in _req['code'].split(';') if any(l.strip() and not l.strip().startswith('--') for l in p.splitlines())]""",
          """        # [1.7.0] #30 só corta no ';' que termina um comando (não no de comentário, texto entre aspas ou nome)
        import re as _re
        _partes, _buf = [], ''
        for _tr in _re.split('(;)', _req['code']):
            _buf += _tr
            if _tr == ';' and sqlite3.complete_statement(_buf):
                _partes.append(_buf); _buf = ''
        _partes.append(_buf)
        _partes = [p for p in _partes if _re.sub(r'--[^\\\\n]*|/\\\\*.*?(\\\\*/|$)', '', p, flags=_re.S).strip(' \\\\t\\\\r\\\\n;')]""", 'sql ;')
    h = t("x.nome+' ('+x.colunas.join(', ')+')').join('; ')", "x.nome+' ('+x.colunas.join(', ')+')').join(' · ')", 'comentario tabelas')
    # ---- #11 tarefas
    h = t("if(optional){if(s.optional.includes(id))return true;if(s.optional.length>=2)return false;s.optional.push(id);}",
          "if(optional){if(s.optional.includes(id))return true;const extra=i=>!/^(ex|pl|sn|tp)\\d/.test(i);   /* [1.7.0] #11 pedido do dia a dia não ocupa vaga de extra */\n"
          "  if(extra(id)&&s.optional.filter(extra).length>=2)return false;s.optional.push(id);}", 'vagas')
    h = t("base.optional.slice(0,2)", "[...new Set(base.optional)].slice(0,8)", 'save vagas')
    h = t("transaction(()=>{acceptMission(state,e.id,true);state.exAceitos=(state.exAceitos||0)+1;});toast(",
          "if(!transaction(()=>{if(!acceptMission(state,e.id,true))return false;state.exAceitos=(state.exAceitos||0)+1;return true;})){toast('Não consegui registrar o pedido de '+actorName(e.owner)+'. Tente de novo.');return;}toast(", 'aceitar')
    # ---- #29 copa do seu Arnaldo e parede
    COPA = "x<1.77&&z>9.75&&z<12.55"
    h = t("function freeNoObs(x,z,who='player'){",
          "/* [1.7.0] #29 a copa ao lado da sala do seu Arnaldo é só dele: o jogador não entra */\n"
          "function hcCopaArnaldo(x,z){return currentFloor===1&&%s;}\n"
          "function freeNoObs(x,z,who='player'){if(who==='player'&&hcCopaArnaldo(x,z)&&!hcCopaArnaldo(pos.x,pos.z))return false;" % COPA, 'copa livre')
    h = t("function banheiroProibido(p){", "function banheiroProibido(p){if(hcCopaArnaldo(p.x,p.z)&&!hcCopaArnaldo(pos.x,pos.z))return 'Copa do seu Arnaldo';", 'copa proibida')
    h = t("e=>avisoRosto('renata',e.detail.sala==='Feminino'?", "e=>avisoRosto('renata',e.detail.sala==='Copa do seu Arnaldo'?'{jogador}, essa copa é só do seu Arnaldo. O café da equipe fica no corredor, do lado do bebedouro.':e.detail.sala==='Feminino'?", 'aviso copa')
    h = t("{x:1.0,z:11.0,acao:'pano',espera:7,giro:-90},", "", 'Lourdes fora da copa')
    h = t("free:(x,z)=>free(x,z,'office'),", "free:(x,z)=>free(x,z,'office'),\n parede:(a,b)=>hcCruzaParede(a,b),   /* [1.7.0] #29 */\n proibido:p=>banheiroProibido(p),", 'parede')
    ini = "try{const P=al.pos,an=o.floor?.();if(al.nome==='Cafeteira'"
    h = t("P.x>1.88&&P.x<9.06&&P.z>9.83&&!(P.x>4.61&&P.z<12.03)){avisoRosto('renata','{jogador}, essa cafeteira \\u00e9 do seu Arnaldo. A da copa \\u00e9 para a equipe toda.');return;}",
          "P.x<9.06&&P.z>9.75&&!(P.x>4.61&&P.z<12.03)){avisoRosto('renata','{jogador}, essa cafeteira \\u00e9 do seu Arnaldo. O caf\\u00e9 da equipe fica no corredor, do lado do bebedouro.');return;}", 'cafeteira Arnaldo')
    h = t("const hcVe=c=>{try{", "const hcVe=c=>{try{if(hcParede(c,al.pos))return false;", 'ver objeto')
    h = t("function usarObjetoAura(al){",
          "/* [1.7.0] #29 há parede entre o ponto e o objeto? (para 0,2 m antes do centro: objeto encostado na parede não conta) */\n"
          "function hcParede(a,P){try{const L=Math.hypot(P.x-a.x,P.z-a.z);if(L<.25)return false;const k=(L-.2)/L;return !!root.hcOffice.parede(a,{x:a.x+(P.x-a.x)*k,z:a.z+(P.z-a.z)*k});}catch{return false;}}\n"
          "function usarObjetoAura(al){", 'hcParede')
    h = t("let alvo=null;for(const c of cand){let ok=false;try{ok=o.walkTo(c);}catch{}if(ok){alvo=c;break;}}\n if(!alvo){toast('Não consegui chegar até lá.');return;}\n let n=0;usoObjeto",
          "let alvo=null;for(const c of cand){if(!c.ve&&hcParede(c,al.pos))continue;let ok=false;try{ok=o.walkTo(c);}catch{}if(ok){alvo=c;break;}}\n if(!alvo){toast('Não consegui chegar até lá.');return;}\n if(o.proibido?.(alvo))return;\n let n=0;usoObjeto", 'nunca pela parede')
    # fotos e objetos guardados
    h = t("if(Math.hypot(pl.x-P.x,pl.z-P.z)<=raio){fim();return;}\n", "if(Math.hypot(pl.x-P.x,pl.z-P.z)<=raio&&!hcParede(pl,P)){fim();return;}\n", 'foto perto')
    h = t("let alvo=null;for(const c of cand){let ok=false;try{ok=o.walkTo(c);}catch{}if(ok){alvo=c;break;}}\n  if(!alvo)",
          "let alvo=null;{const fino=[];for(let r=.8;r<2.05;r+=.15)for(let k=0;k<48;k++){const a=k*Math.PI/24,c={x:P.x+Math.cos(a)*r,z:P.z+Math.sin(a)*r};if(o.free(c.x,c.z))fino.push(c);}\n   fino.sort((u,v)=>Math.hypot(u.x-P.x,u.z-P.z)-Math.hypot(v.x-P.x,v.z-P.z));cand.push(...fino);}   /* [1.7.0] sala apertada: procura também nos vãos */\n  for(const c of cand){if(hcParede(c,P))continue;let ok=false;try{ok=o.walkTo(c);}catch{}if(ok){alvo=c;break;}}\n  if(!alvo)", 'foto parede')
    h = t("Math.hypot(q.x-P.x,q.z-P.z)<=raio&&!o.player().path)", "Math.hypot(q.x-P.x,q.z-P.z)<=raio&&!o.player().path&&!hcParede(q,P))", 'foto fim')
    # ---- #39 quina do carrinho: a rota passa raspando e o passo curto barrava para sempre; depois de 0,4 s ignora só essa barreira
    h = t("function hcBarreiraLimpeza(x,z){let r;", "let hcSemBarreira=false;\nfunction hcBarreiraLimpeza(x,z){if(hcSemBarreira)return false;let r;", 'carrinho barreira')
    h = t("officeRoutePlanning=anterior;if(soFolha){", "officeRoutePlanning=anterior;let raspa=false;if(!soFolha&&jogadorTravado>.4){hcSemBarreira=true;try{raspa=clear(pos,next);}finally{hcSemBarreira=false;}}if(soFolha||raspa){", 'carrinho passo')
    # ---- #37 três avisos
    h = t("Bebedouro:'Você tomou um gole de água.',Cafeteira:'A cafeteira está quentinha. Café fresco.',", "", 'aviso cafe e agua')
    h = t(",'Sofá':'Você descansou um instante no sofá.'};", "};\nconst SEM_AVISO=new Set(['Bebedouro','Cafeteira','Sofá']);   /* [1.7.0] #37 */", 'aviso sofa')
    h = t("toast(TEXTO_OBJETO[al.nome]||al.nome+': nada para fazer agora.');", "if(!SEM_AVISO.has(al.nome))toast(TEXTO_OBJETO[al.nome]||al.nome+': nada para fazer agora.');", 'sem aviso')
    return h
