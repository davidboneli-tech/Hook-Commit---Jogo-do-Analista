"""Pedido do David, 18/12/2026 (01_documentacao/falas_apresentacao_e_horizonte.md).

1. Cada NPC se apresenta UMA vez: na primeira conversa na mesa ou na cena, o que vier antes.
   A fala leva o trecho ⟦conhece:id|primeira vez|já conhece⟧. speak() escolhe a versão e,
   quando a fala aparece na tela, o jogo guarda state.conhecidos[id].
   Save antigo: conta como conhecido quem já fez a primeira conversa da mesa ou já viu a cena da apresentação.
2. Botão "Sobre o Projeto Horizonte": fala própria de cada NPC em 3 fases (depois da H02, da N03 e da H25).
   Antes repetia a última fala do NPC numa cena (muitas vezes a apresentação).
"""
import json
import hcmod

# ---------- 1. textos (conteúdo da campanha) ----------
TEXTOS = [
    # H02
    ("Bom dia, {jogador}. Para você que ainda não me conhece, eu sou o Eduardo, diretor-geral. Chegou",
     "⟦conhece:eduardo|Bom dia, {jogador}! Muito prazer, eu sou o Eduardo, diretor-geral. Que bom ter você na sua primeira reunião com a gente.|Bom dia, {jogador}! Que bom ter você na sua primeira reunião com a gente.⟧ Chegou"),
    ("E é uma oportunidade e tanto! Eu sou o Roberto, do comercial. A procura",
     "E é uma oportunidade e tanto! ⟦conhece:roberto|Olá, {jogador}, tudo bem? Eu sou o Roberto, do setor comercial!|Pode anotar, {jogador}.⟧ A procura"),
    ("Oi, {jogador}, sou a Tereza, do financeiro. Venda",
     "⟦conhece:tereza|Oi, {jogador}, tudo bem? Eu sou a Tereza, cuido do financeiro.|Anota essa, {jogador}.⟧ Venda"),
    ("Oi, {jogador}, meu nome é Sérgio, do setor de operações. A fila de pedidos lá embaixo dobrou.",
     "⟦conhece:sergio|Oi, {jogador}, prazer! Meu nome é Sérgio, cuido das operações e do depósito.|{jogador}, você precisa ver como está o depósito.⟧ A fila de pedidos dobrou."),
    ("Eu sou o Arnaldo, o dono disso tudo. Comecei",
     "⟦conhece:arnaldo|Muito prazer, {jogador}. Eu sou o Arnaldo, o dono disso tudo.|Deixa eu contar uma coisa, {jogador}.⟧ Comecei"),
    # H03
    ("Eu sou a Patrícia, cuido do atendimento. Temos",
     "⟦conhece:patricia|Prazer, eu sou a Patrícia, cuido do atendimento aos clientes.|⟧ Temos"),
    ("Ah! Olá! Eu sou a Camila, a recepcionista, fui eu que atendi. O pedido",
     "⟦conhece:camila|Ah, olá, tudo bem? Eu sou a Camila, da recepção, e fui eu que atendi.|Fui eu que atendi.⟧ O pedido"),
    # H05
    ("Eu sou o Marcos, da TI. Lê a mensagem",
     "⟦conhece:marcos|Prazer, eu sou o Marcos, da TI!|⟧ Lê a mensagem"),
    # mesa · primeira conversa
    ("Oi, sou o Marcos, da TI. Cuido dos computadores",
     "⟦conhece:marcos|Oi, tudo bem? Eu sou o Marcos, da TI!|Oi, {jogador}! Já está se entendendo com o computador?⟧ Cuido dos computadores"),
    ("Oi! Me chamo Patrícia, sou do atendimento. Aqui é",
     "⟦conhece:patricia|Olá, tudo bem? Eu me chamo Patrícia e cuido do atendimento!|Oi, {jogador}, senta um minutinho!⟧ Aqui é"),
    ("Você é do pessoal dos dados? Prazer, sou Sérgio, operações. Eu cuido",
     "⟦conhece:sergio|Você é do pessoal dos dados? Prazer, eu sou o Sérgio, das operações!|E aí, {jogador}, veio conhecer o depósito?⟧ Eu cuido"),
    ("Quem é você? Hum, deixa pra lá! Eu sou o Arnaldo, o dono daqui. Não repara",
     "⟦conhece:arnaldo|Opa, gente nova por aqui! Muito prazer, eu sou o Arnaldo, o dono da casa.|Ah, {jogador}! Senta aí um pouquinho.⟧ Não repara"),
    ("Opa! Me chamo Eduardo, sou o diretor-geral. Tenho",
     "⟦conhece:eduardo|Opa, tudo bem? Eu me chamo Eduardo, sou o diretor-geral.|Opa, {jogador}, tudo bem?⟧ Tenho"),
    ("Olha, gente nova! Tudo bem? Sou o Roberto, diretor comercial. Se precisar",
     "⟦conhece:roberto|Olha, gente nova! Olá, tudo bem? Eu sou o Roberto, do setor comercial!|Olha quem apareceu! Tudo bem, {jogador}?⟧ Se precisar"),
    ("Bom dia! Fique à vontade, sente-se. Me chamo Tereza e sou gerente financeira. Já que",
     "⟦conhece:tereza|Bom dia, tudo bem? Fique à vontade, sente-se. Eu me chamo Tereza e cuido do financeiro.|Bom dia, {jogador}! Fique à vontade, sente-se.⟧ Já que"),
    ("Oi! Eu sou a Camila, da recepção. Tudo que chega",
     "⟦conhece:camila|Oi, tudo bem? Eu sou a Camila, da recepção!|Oi, {jogador}! Passou para dar um oi na recepção?⟧ Tudo que chega"),
    ("Sou o Diego e cuido do marketing: redes sociais, campanhas de publicidade e o site.",
     "Prazer, eu sou o Diego, do marketing! Cuido das redes sociais, das campanhas de publicidade e do site."),
    ("Bom dia! Sou a Lúcia, cuido da agenda da diretoria.",
     "Bom dia, tudo bem? Eu sou a Lúcia e cuido da agenda da diretoria."),
]

# ---------- 2. motor ----------
FUNCS = r"""
/* [18/12 David] apresentação uma vez só: ⟦conhece:id|primeira vez|já conhece⟧ */
const HC_CENA_APRESENTA={eduardo:'H02',roberto:'H02',tereza:'H02',sergio:'H02',arnaldo:'H02',patricia:'H03',camila:'H03',marcos:'H05'};
const HC_RX_CONHECE=/⟦conhece:(\w+)\|([^|⟧]*)\|([^⟧]*)⟧/g;
function hcConhece(id){return !!(state.conhecidos?.[id]||state.asked?.[id+':papo:recem']!==undefined||(HC_CENA_APRESENTA[id]&&state.scenes?.[HC_CENA_APRESENTA[id]]));}
function hcLimpaConhece(t){return String(t).replace(HC_RX_CONHECE,(m,id,a,b)=>hcConhece(id)?b:a).replace(/ {2,}/g,' ').trim();}
function hcApresenta(lines){if(!Array.isArray(lines))return lines;return lines.map(l=>{if(typeof l?.texto!=='string'||!l.texto.includes('⟦conhece:'))return l;let quem=null;
 const t=l.texto.replace(HC_RX_CONHECE,(m,id,a,b)=>{if(hcConhece(id))return b;quem=id;return a;}).replace(/ {2,}/g,' ').trim();return {...l,texto:t,_conhece:quem};});}
"""
TF_A = "const textoFala=l=>(typeof l.texto==='string'?l.texto:(l.texto?.[registro(state,l.personagem,rank())]||l.texto?.colega||l.texto?.recem||'')).replaceAll('{passado}',passado());"
TF_B = (FUNCS + "const textoFala=l=>hcLimpaConhece((typeof l.texto==='string'?l.texto:(l.texto?.[registro(state,l.personagem,rank())]||l.texto?.colega||l.texto?.recem||'')).replaceAll('{passado}',passado()));")

SP_A = " if(dialogue)closeDialogue();suspendedInert=root.hasAttribute('inert');"
SP_B = " lines=hcApresenta(lines);   /* [18/12 David] apresentação uma vez só */\n" + SP_A

RD_A = " const frase=String(textoFala(l)).replaceAll('{jogador}',name()),"
RD_B = " if(l._conhece)(state.conhecidos??={})[l._conhece]=1;   /* [18/12 David] apareceu na tela: agora se conhecem */\n" + RD_A

# ---------- 3. botão "Sobre o Projeto Horizonte" ----------
HORIZONTE = {
 "helena": ["Cada setor trouxe um número diferente, e todos estão certos do seu jeito. O nosso trabalho é mostrar se eles contam a mesma história.",
            "Com a Rede Supra, o Horizonte deixou de ser ideia. Agora a pergunta é quanto a gente aguenta sem tropeçar.",
            "Você já sabe mais desse projeto do que eu sabia no começo. Confia no método e mostra só o que o dado sustenta."],
 "renata": ["Se o Horizonte sair, vai ter gente nova chegando. Eu fico de olho para ninguém se sentir perdido como no primeiro dia.",
            "Piloto bom é piloto com gente descansada. Se a equipe começar a fazer hora extra demais, me avisa, tá?",
            "Tem muita coisa pesando nessa decisão, {jogador}. Faz o seu trabalho com calma, que a parte das pessoas eu seguro."],
 "marcos": ["Para mim, Horizonte é mais usuário, mais arquivo e mais coisa travando. Mas se vier com computador novo, eu topo.",
            "O piloto vai precisar de dado limpo todo dia. Já estou separando um espaço no servidor só para isso.",
            "Os arquivos da análise estão todos com cópia. Se alguém pedir, você sabe de onde veio cada número."],
 "patricia": ["Cliente novo é ótimo, desde que a gente consiga cuidar bem dos antigos. A dona Cida não pode virar exceção.",
              "A Rede Supra vai cobrar prazo como ninguém. Se o atendimento souber a data certa, metade do problema some.",
              "Do meu lado, o que importa é um só: a gente promete o que consegue cumprir. Põe isso na apresentação, por favor."],
 "sergio": ["Antes de ampliar, alguém precisa olhar a fila do depósito. Hoje ela já está maior do que a gente dá conta.",
            "Com a Rede Supra, o depósito vira outra coisa. Se o piloto começar pequeno, eu consigo segurar sem atrasar ninguém.",
            "A fila melhorou desde o piloto, e isso é número de verdade. Só não deixa ninguém prometer volume que a gente não separa."],
 "arnaldo": ["Eu quero crescer, {jogador}, mas quero continuar conhecendo cada cliente pelo nome. Me ajuda a não perder isso.",
             "Contrato grande assusta e anima ao mesmo tempo. Já vi empresa quebrar por crescer rápido demais.",
             "Ando pensando muito no que eu construí e no que vem depois. Me traz a verdade, mesmo que ela seja pequena."],
 "eduardo": ["A decisão ainda está aberta. Eu só preciso que os números de cada setor conversem antes da gente apostar alto.",
             "O piloto é a nossa forma de testar sem apostar a empresa. Quero números simples, que caibam numa página.",
             "Tem mais coisa em jogo do que parece, {jogador}. Por isso a sua análise precisa estar redonda e ser honesta."],
 "roberto": ["O telefone não para! Se a gente ampliar agora, eu fecho uns três clientes novos fácil. Confia no comercial.",
             "A Rede Supra é o maior contrato da nossa história! Eu sei que o piloto é prudente, mas dá uma pressa…",
             "Tô revisando os meus números com mais cuidado, viu? Às vezes a gente quer tanto que vê cliente onde ainda não tem."],
 "diego": ["Se o Horizonte sair, eu já tenho até a campanha na cabeça! Só falta a Tereza aprovar a verba, né…",
           "Aprendi a lição: clique não é pedido. Agora acompanho o cliente do site até a entrega.",
           "Refiz aquele gráfico com o eixo certinho. Ficou menos bonito, mas agora ele diz a verdade."],
 "tereza": ["Crescer com dinheiro que ainda não entrou é como gastar o salário do mês que vem. Eu prefiro olhar o caixa.",
            "A multa da Rede Supra me tira o sono. Três semanas de atraso e a conta não fecha mais.",
            "Tem decisão grande na mesa da diretoria, e eu preciso de número que eu consiga defender. Conto com você."],
 "camila": ["Pela recepção já dá para sentir: tem mais entregador, mais visita, mais telefone. O Horizonte já começou um pouco.",
            "Agora toda ligação é 'é da Rede Supra?'. Eu anoto tudo, viu? Se precisar de algum registro, me pede.",
            "Ouço um monte de coisa aqui na frente, mas não repasso. Só espero que, no fim, a casa continue com o mesmo clima."],
 "lucia": ["O Horizonte já tem três reuniões marcadas esta semana. Se você for chamado, chega cinco minutos antes, combinado?",
           "A agenda do Eduardo virou um quebra-cabeça com esse contrato. Ainda bem que café não precisa de convite.",
           "A reunião da apresentação está marcada. Revisa os slides na véspera, não no dia, que a impressora sempre resolve travar."],
 "caio": ["Horizonte é tipo DLC da empresa: conteúdo novo, mais missão e mais chefão. Tô dentro!",
          "O piloto é a fase de treino antes do chefão. Se der game over aqui, pelo menos tem checkpoint.",
          "Chegamos no último mundo, {jogador}! Só não esquece de salvar o jogo antes da apresentação."],
 "bianca": ["Se ampliar, vai ter mais papel para arquivar. Já estou comprando mais pasta colorida, só por precaução.",
            "Separei todos os contratos antigos de fornecedor. Se o piloto precisar, eu acho em dois minutos.",
            "Organizei a pasta da apresentação por cor e por data. Juro que é mais bonita do que parece."],
 "lourdes": ["Projeto com nome bonito, né? Eu fico sabendo das coisas pela copa, mas não pergunto. Pergunta demais suja o chão.",
             "Ouvi falar desse contrato grande. Vai ter gente nova? Pergunto por causa da limpeza: mais sala, mais cafezinho.",
             "O seu Arnaldo anda cansado com esse projeto. Quando vai ser a tal apresentação? Só pra eu deixar a sala bem limpinha."],
}
PA_A = "function projectAnswer(id,chapter){const lines=story.filter("
PA_B = ("const HC_HORIZONTE=" + json.dumps(HORIZONTE, ensure_ascii=False) + ";   /* [18/12 David] fala própria por fase */\n"
        "function projectAnswer(id,chapter){const fx=HC_HORIZONTE[id];if(fx)return fx[state.scenes.H25?2:state.scenes.N03?1:0];return projectAnswerAntigo(id,chapter);}\n"
        "function projectAnswerAntigo(id,chapter){const lines=story.filter(")


def aplicar(h):
    for i, (a, b) in enumerate(TEXTOS):
        h = hcmod.trocar(h, a, b, 'apresentação %d' % (i + 1))
    h = hcmod.trocar(h, TF_A, TF_B, 'apresentação: textoFala')
    h = hcmod.trocar(h, SP_A, SP_B, 'apresentação: speak')
    h = hcmod.trocar(h, RD_A, RD_B, 'apresentação: marca conhecido')
    h = hcmod.trocar(h, PA_A, PA_B, 'Projeto Horizonte por fase')
    return h
