"""1.4.2 · etapa 1 das anotações do David no teste da 1.4.1 (01_documentacao/pendencias_proximas_builds.md).

(25) Todo o som parou e recarregar não trazia de volta.
     Causa: a música e os sons do escritório só ligam quando a tela do jogador avisa "hc-player-confirmed".
     No "Continuar partida" (e no "Voltar ao jogo" do crachá) a tela fechava sem avisar, então depois de
     reabrir um jogo salvo o escritório ficava mudo para sempre. Só tocavam o vídeo de abertura e a estrela
     da entrega, que não dependem desse aviso. Agora a tela avisa também ao continuar.

"É significativo?" (Prof. Hélio, pedido pessoal) rodava certo, mas o Entregar dizia "Execute o código antes de entregar".
     Causa: a tarefa foi aberta sem ter sido aceita (sem registro em state.missions). O Rodar mostra a saída, mas só
     guarda a saída (e o código) quando o registro existe; a entrega procura a saída guardada e não acha.
     Reproduzido na cópia de teste com o "Número com cara de brasileiro". Agora o Rodar cria o registro que falta.

(20, 28, 35) Conversar com a Helena levava o jogador à recepção, na mesa da Camila.
     Causa: no cenário salvo do editor (v140/dados_editor_20261206/layout.json, npcs.Helena.conversa) o ponto de
     conversa da Helena está em x 11,40 · z 12,98, na recepção, a 12,6 m da mesa dela (x 6,65 · z 1,25).
     Os outros NPCs têm o ponto a menos de 3 m da mesa. Agora um ponto de conversa a mais de 3 m do lugar do
     NPC é ignorado e o jogo escolhe um ponto livre perto dele, na mesma sala (o comportamento sem ponto marcado).

(34) Aviso "📧 E-mail de Eduardo Ferraz" (A maior venda do dia) e da Bianca, mas nenhum e-mail no computador.
     Causa: os pedidos com canal 'email' só geravam o aviso; a Caixa de entrada mostra apenas as mensagens fixas e
     as da trama. Agora a campanha lista os pedidos por e-mail já avisados (hcCampaign.emailsPedidos, sem gravar nada
     novo no save) e a Caixa de entrada mostra cada um como e-mail, com o texto do pedido.

(16) Entrando no computador, o tutorial novo (tour da Renata, 1.4.1) não começou; pelo Manual funcionava.
     Causa: o tour novo usa a mesma marca de "já visto" do tour da 1.4.0 (localStorage hc-tour-pc-v1). Quem viu o
     tour antigo nunca recebe o novo. Agora a marca é hc-tour-pc-v2: o tour novo abre uma vez para todo mundo.

uso como módulo: h = etapa1_142.aplicar(h)   (build arquivo único, hcmod.BRUTO ligado)"""
import hcmod, embutido


def aplicar(h):
    # (25) som volta ao continuar a partida
    # a tela do jogador é o módulo game/player-selection.mjs (em __hcEmbeddedModules): o hcmod não entra lá
    h = embutido.trocar(h, "if(viewOnly||mode==='resume'){dialog.close();return;}",
                     "if(viewOnly||mode==='resume'){dialog.close();root.dispatchEvent(new win.Event('hc-player-confirmed'));return;}"
                     "   /* [1.4.2] #25 continuar a partida também liga música e sons do escritório */",
                     '1.4.2 #25 som ao continuar')
    # "É significativo?": rodar registra a tarefa aberta sem aceite, para a saída valer na entrega
    h = hcmod.trocar(h, "async function rodarCodigo(){\n const def=missaoAtual();if(!def)return;",
                     "async function rodarCodigo(){\n const def=missaoAtual();if(!def)return;"
                     "if(def.exercicio&&!state.missions[def.id])transaction(()=>{state.missions[def.id]={draft:{},approved:false,attempts:0};});"
                     "   /* [1.4.2] tarefa aberta sem aceite: sem o registro a saída não era guardada e a entrega recusava */\n",
                     '1.4.2 saída guardada na tarefa sem aceite')
    # (20, 28, 35) ponto de conversa longe do NPC (Helena → recepção) não vale
    h = hcmod.trocar(h, "if(n.pontoConversa&&free(n.pontoConversa.x,n.pontoConversa.z)&&route(pos,n.pontoConversa))",
                     "if(n.pontoConversa&&Math.hypot(n.pontoConversa.x-n.placement.x,n.pontoConversa.z-n.placement.z)<3"
                     "&&free(n.pontoConversa.x,n.pontoConversa.z)&&route(pos,n.pontoConversa))",
                     '1.4.2 #20 ponto de conversa perto do NPC')
    # (34) pedidos por e-mail aparecem na Caixa de entrada
    h = hcmod.trocar(h, "root.hcCampaign.vinculos=()=>",
                     "/* [1.4.2] #34 pedidos que chegam por e-mail (já avisados) para a Caixa de entrada do computador */"
                     "root.hcCampaign.emailsPedidos=()=>EXERCICIOS.filter(e=>e.canal==='email'&&(state.missions[e.id]||state.exAvisado===e.id)).map(e=>{"
                     "const p=content.elenco?.[e.owner]||{},nome=e.de||p.nome||actorName(e.owner);"
                     "return {pedido:e.id,name:nome,initials:nome.split(' ').filter(Boolean).slice(0,2).map(x=>x[0]).join('').toUpperCase(),"
                     "role:p.funcao||'E-mail',color:'#e4e0d2',time:'Pedido',subject:e.title,preview:'Pedido por e-mail: abra em Tarefas.',"
                     "body:[String(e.request).replace(/\\{jogador\\}/g,profile()?.name||'você'),'O pedido está em Tarefas, no computador.']};});\n"
                     "root.hcCampaign.vinculos=()=>",
                     '1.4.2 #34 lista de e-mails de pedido')
    h = hcmod.trocar(h, "people.push({...m,action:''});}}catch(e){}}",
                     "people.push({...m,action:''});}"
                     "for(const m of (hcCampanhaPai()?.emailsPedidos?.()||[])){if(people.some(p=>p.pedido===m.pedido))continue;people.push({...m,action:''});}"
                     "   /* [1.4.2] #34 */\n}catch(e){}}",
                     '1.4.2 #34 e-mails de pedido na Caixa de entrada')
    # (34) e-mail sem ação (pedidos e trama) não mostra o botão vazio com seta (levava à Carreira)
    h = hcmod.trocar(h, "inboxSelected===0&&!p.retail&&!p.retailResponse?'':",
                     "(inboxSelected===0||!p.action)&&!p.retail&&!p.retailResponse?'':",
                     '1.4.2 #34 sem botão vazio no e-mail')
    # (16) tour novo com marca própria de "já visto"
    h = hcmod.trocar(h, "hc-tour-pc-v1", "hc-tour-pc-v2", '1.4.2 #16 tour novo abre uma vez', n=4)
    return h
