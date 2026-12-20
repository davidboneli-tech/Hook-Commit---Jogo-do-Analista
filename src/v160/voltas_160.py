"""Pedido do David (18/12/2026, sincronização da história): "vamos explorar mais esse momento [volta à mesa]...
curiosidade sobre o npc, tipo o Sérgio sobre a foto na moto, a Tereza fazendo trilha, a Camila viajando".
Proposta aprovada em 01_documentacao/proposta_sincronizacao_historia.md (parte 3).

Antes: depois de cada entrega, a volta à mesa era a mesma fala para todos:
"Vi a sua entrega, {jogador}. Ficou certinho, valeu!", dita pelo primeiro colega da cena.
Agora cada cena com tarefa tem 2 ou 3 falas próprias: o agradecimento cita o que foi achado, depois uma
curiosidade da pessoa ou uma pista sutil que já existe na história (nada de fato novo da trama).
Quem fala é a pessoa certa da cena, e o jogador vai até ela.
Se a pessoa estiver fora (Helena de licença), fica a fala antiga.
"""
import json
import hcmod

S = 'sorrindo'
N = 'neutro'


def f(p, t, e=S):
    return {'personagem': p, 'expressao': e, 'texto': t}


VOLTAS = {
    'H01': [f('helena', 'Primeira entrega no ar, {jogador}! Organizada e no prazo. É assim que se começa.'),
            f('helena', 'Uma dica de quem tá aqui há tempo: o café da copa é melhor antes das nove. Depois o comercial acaba com ele.')],
    'H04': [f('camila', 'Vi sua conferência, {jogador}. Duas linhas, um comprovante só. O Caio já colou um post-it no monitor: "lançar UMA vez".'),
            f('camila', 'Ah, e o Gilberto mandou agradecer. Disse que os cascos vazios estão voltando limpinhos demais pela garagem. Em vinte anos de rota, ele nunca viu isso.', N)],
    'H05': [f('renata', '{jogador}, levei suas respostas pra reunião e ninguém me pegou desprevenida. Explicar fácil assim é raro, viu?'),
            f('renata', 'E obrigada por avisar onde a informação era fraca. Prefiro assim, sempre. Minha porta tá aberta, tá?')],
    'H08': [f('diego', 'Vi o seu passo a passo da campanha, {jogador}. Doeu um pouquinho, mas eu entendi: muita gente olhou e pouca gente comprou.', N),
            f('diego', 'O slide da comemoração virou slide de aprendizado. Na próxima campanha eu acompanho o pedido, não só o clique. Pode cobrar!')],
    'H09': [f('bianca', 'Arquivo certo no lugar certo, e os outros marcados como rascunho. Você tem alma de arquivista, {jogador}.'),
            f('bianca', 'Sabe quem me ensinou a guardar tudo? Minha avó. Ela guardava recibo de tudo numa lata de biscoito. Puxei a ela, né?')],
    'H10': [f('camila', 'Mandei seu relatório pro financeiro, {jogador}. Agora todo mundo sabe que a copiadora trabalhou muito por causa de reimpressão, não de venda.'),
            f('camila', 'O Caio jurou que nunca mais aperta o botão duas vezes. Eu dou uma semana.'),
            f('camila', 'Ah, a Lourdes passou aqui e levou umas folhas velhas que estavam perto da copiadora. Disse que era pra não molhar. Nem tava chovendo.', N)],
    'H11': [f('sergio', 'Sua linha do tempo deixou claro o que veio primeiro e o que veio depois, {jogador}. Agora a gente discute a coisa certa, sem caçar culpado.'),
            f('sergio', 'Tá vendo a foto ali na mesa? Eu e a moto, numa estradinha de terra no interior. Prometi que volto lá quando a fila de separação parar de dobrar.'),
            f('sergio', 'Do jeito que você deixou tudo à vista, acho que vou ter que marcar essa viagem.')],
    'H14': [f('tereza', 'Conciliação fechada, centavo por centavo. Pouca gente tem paciência pra isso, {jogador}. Eu reparo.'),
            f('tereza', 'Sábado eu subo a trilha da chapada de novo, a da foto aqui na mesa. Lá em cima não tem nota fiscal nem boleto.'),
            f('tereza', 'Só aquele pagamento da LS ainda fica rodando na minha cabeça. Deve ser bobagem minha.', N)],
    'H15': [f('lourdes', 'Vi que você separou a luz da fila, {jogador}. Era isso mesmo. A luz voltou rápido; as caixas é que ficaram no caminho.', N),
            f('lourdes', 'Eu reparo nessas coisas. Quem limpa o chão vê por onde todo mundo passa.', N)],
    'H16': [f('camila', 'A Patrícia passou a manhã mostrando sua conta pra todo mundo. Ninguém tinha visto que o pedido do fim da tarde esperava muito mais.'),
            f('camila', 'Sabe a foto de Paris na minha mesa? Juntei dois anos pra ir. Fiquei uma hora na fila da torre e achei lindo mesmo assim. Fila boa é a que anda.'),
            f('camila', 'Ah, outra coisa… ligou um homem hoje procurando alguém que eu nem sei se trabalha aqui. Não quis deixar nome. Esquisito, né?', 'preocupada')],
    'H18': [f('eduardo', 'Li sua hipótese e o critério de sucesso, {jogador}. Curto e claro, do jeito que eu consigo ler. Agora dá pra começar pequeno sem medo.'),
            f('eduardo', 'No fim de semana vou pescar com meu irmão. Pescaria é igual: começa com uma vara só e vê se o peixe morde.')],
    'H20': [f('caio', 'Rodei seu relatório do zero, sem pedir ajuda, e cheguei no mesmo número! Missão cumprida, {jogador}.'),
            f('caio', 'Sabe o que eu faço de noite? Monto miniatura de nave espacial. Manual bom é igual ao seu: cada passo no lugar certo.')],
    'H24': [f('sergio', 'Vi que você anotou como tá tudo hoje, antes do piloto começar. Assim, quando melhorar, a gente vai saber quanto melhorou de verdade.'),
            f('sergio', 'A Helena liga todo dia lá do hospital pra saber de você, sabia? O pai dela tá melhorando. E ela tá orgulhosa, viu?')],
    'H25': [f('diego', 'Segurei a postagem e refiz com a mesma régua. O crescimento ficou menor, mas é de verdade, e esse eu posso mostrar sem medo.'),
            f('diego', 'Minha mãe sempre fala que foto bonita demais a gente desconfia. Ela ia te adorar, {jogador}.')],
    'H26': [f('bianca', 'Organizei os números antigos com a definição de hoje. O seu Arnaldo leu tudo duas vezes, com aquela caneta vermelha na mão.'),
            f('bianca', 'Ele não comentou mais nada da gaveta. Mas guardou o cartão-postal no bolso da camisa. Eu vi.', 'surpresa')],
    'H28': [f('sergio', 'Cronometrei a semana inteira, como prometi. As duas viagens aconteciam todo dia. Com a prateleira do Omar, o corredor ficou livre.'),
            f('sergio', 'Engraçado: a Lourdes viu isso antes de todo mundo. Ela sempre vê primeiro.', N)],
    'H30': [f('helena', 'Li seu relatório inteiro no meu primeiro dia de volta, {jogador}. Você deixou claro o que sabe e o que ainda não sabe. Isso é o mais difícil.'),
            f('helena', 'Meu pai mandou um abraço, viu? Contei de você lá no hospital e ele disse: "essa pessoa vai longe".')],
}

JS = ("/* [18/12 David] a volta à mesa depois da entrega: falas próprias por cena, com a pessoa certa */\n"
      "const HC_VOLTA=" + json.dumps(VOLTAS, ensure_ascii=False, separators=(',', ':')) + ";\n"
      "function hcVoltaPronta(c){try{const v=HC_VOLTA[c.id];return !!(v&&c.missao_semantica&&state.missions[c.missao_semantica]&&missionDone(state,c.missao_semantica,root.hcTasks.history())&&!hcAusente(v[0].personagem));}catch{return false;}}\n")

ST_A = "function startScene(c){\n if(!readyScene(state,c,rank()))return;const first=c.falas.find(l=>NPC_KEYS[l.personagem]);if(!first)return;\n travelTo(first.personagem,()=>playScene(c));\n}"
ST_B = (JS + "function startScene(c){\n if(!readyScene(state,c,rank()))return;const first=c.falas.find(l=>NPC_KEYS[l.personagem]);if(!first)return;\n "
        "travelTo(hcVoltaPronta(c)?HC_VOLTA[c.id][0].personagem:first.personagem,()=>playScene(c));\n}")

VT_A = "speak([{personagem:quem,expressao:'sorrindo',texto:'Vi a sua entrega, {jogador}. Ficou certinho, valeu!'}],{title:c.titulo,onfinish:finish});return;}"
VT_B = "speak(hcVoltaPronta(c)?HC_VOLTA[c.id]:[{personagem:quem,expressao:'sorrindo',texto:'Vi a sua entrega, {jogador}. Ficou certinho, valeu!'}],{title:c.titulo,onfinish:finish});return;}"


def aplicar(h):
    h = hcmod.trocar(h, ST_A, ST_B, 'voltas à mesa: quem recebe')
    h = hcmod.trocar(h, VT_A, VT_B, 'voltas à mesa: falas')
    return h
