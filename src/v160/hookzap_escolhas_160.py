"""HookZap · escolhas do jogador reescritas (19/12/2026).

Pedido do David no teste da 1.5.0 (item 6): as frases do menu "Sua resposta" estavam curtas e grossas
("Ele pediu pra não contar."). Amostra da chuva aprovada em 19/12 ("pode fazer todas").
Aqui muda só a frase que o jogador escolhe. As mensagens e as respostas dos colegas continuam as de
hookzap_textos_160.py, e cada escolha foi escrita para combinar com a resposta que vem depois.
Detalhes da trama (nomes, datas, iniciais, fita, caneta vermelha, LS Serviços) não mudam.

Aplicação: um trecho de JS logo depois do overlay de hookzap_textos_160 troca choice.text pelo id.
Não muda a estrutura do HookZap nem o save (o save guarda só a letra da escolha; o texto de uma
escolha já enviada fica como foi enviado).
"""
import json
import hcmod

E = {}

def e(id, a, b, c=None):
    E[id] = {'a': a, 'b': b}
    if c:
        E[id]['c'] = c

# ---------------- A bombona de sexta (água) ----------------
e('agua-01', 'De novo? Vou ver se ainda tem alguma bombona de reserva lá no depósito.',
             'Trocaram ontem que horas? Se a gente souber o horário, fica mais fácil entender.')
e('agua-02', 'Deixa comigo: vou cruzar as entregas com as trocas e ver onde a conta se perde.',
             'E alguém conta as bombonas vazias quando elas voltam? Talvez a resposta esteja aí.')
e('agua-03', 'Segura um minutinho, Gilberto? Vou pedir pra Camila conferir na recepção.',
             'Será que tem casco esquecido em algum canto do prédio? Já aconteceu de sumir assim?')
e('agua-04', 'Acontece, Caio. Apaga a linha repetida e anota a correção, pra ficar registrado.',
             'Sem problema. Mas duplicou quantas? Quero saber se isso explica a conta toda.')
e('agua-05', 'Como assim, Lourdes? Por que logo na sexta ninguém vê nada?',
             'Você viu alguma coisa numa dessas sextas? Pode me contar, fica entre nós.')
e('agua-06', 'Quem costuma ficar no prédio até essa hora na sexta? Você lembra?',
             'Ótimo trabalho, Camila. Continua anotando, mas sem alarde, pra ninguém se assustar.')
e('agua-07', 'Ninguém tá te acusando, Omar. Mas você viu alguém saindo com uma bombona?',
             'Fica tranquilo, ninguém apontou o dedo pra ninguém. Só tô tentando entender.')
e('agua-08', 'Pelo menos os cascos voltaram. Registra a devolução pra conta não ficar furada.',
             'Pela porta errada… A garagem tem câmera? Daria pra ver quem deixa os cascos lá.',
             'Espera, fita adesiva por dentro do gargalo? Que tipo de fita era essa?')
e('agua-09', 'Gostei, Sérgio. Mas e a bombona que some na sexta? Como ela entra nesse controle?',
             'Controle simples é o melhor. Só me diz uma coisa: quem vai atualizar essa lista?')
e('agua-10', 'Fiquei curioso. Já tô indo aí, me espera no bebedouro.',
             'Opa, aconteceu alguma coisa? Fiquei preocupado agora.')

# ---------------- A copiadora que imprime de madrugada ----------------
e('xerox-01', 'Quer que eu abra um chamado com a Vera, da assistência? Assim ela já vem preparada.',
              'Coitada? Que outros problemas essa copiadora tem, Marcos? Agora fiquei curioso.')
e('xerox-02', 'Oi, Vera! Vou pedir pra Camila olhar o visor e já te passo o código.',
              'Pergunta sincera: por que você quer ver o contador de páginas?')
e('xerox-03', 'Normal, Caio, todo mundo já fez isso. Cancela as repetidas que a fila volta a andar.',
              'Tranquilo. Mas olha a fila: tinha mais alguma coisa esperando pra imprimir?')
e('xerox-04', 'Às 3h12? Alguém fica no prédio de madrugada? Isso não faz sentido nenhum.',
              'Antes de pensar em fantasma: o relógio da copiadora tá com a hora certa?')
e('xerox-05', 'Seis horas atrasado… Então 3h12 é, na verdade, 9h12! Horário de expediente.',
              'Que achado, Vera. Ajusta o relógio e registra no chamado, por favor.')
e('xerox-06', 'Envelope pardo, é? E o que tem dentro dele, Bianca?',
              'Melhor não mexer mais. Guarda o envelope do jeito que estava, por enquanto.')
e('xerox-07', 'Desde 2009? E ele ainda lê esse resumo toda semana?',
              'Quer que eu desligue esse agendamento? Ou é melhor falar com ele antes?')
e('xerox-08', 'Então mantém a impressão de terça, Lúcia, só que agora no horário certo.',
              'Tudo bem manter. Mas dá pra mandar por e-mail também? Assim ele tem as duas.')
e('xerox-09', 'Obrigado, Lourdes. Essas folhas de teste pode jogar fora?',
              'Peraí, como você sabe que era de 1995, se não leu?')
e('xerox-10', 'Missão cumprida, Marcos. Pode encerrar o chamado.',
              'Antes de encerrar, guarda o log antigo? Vai que um dia alguém precisa.')

# ---------------- O crachá das 6h12 (chuva) · amostra aprovada ----------------
e('chuva-01', 'Vixe! Avisa a Lúcia? Se metade vai atrasar, as reuniões da manhã não vão rolar.',
              'Eu mesmo cheguei pingando. Por acaso tem guarda-chuva sobrando aí na recepção?')
e('chuva-02', 'Tudo certo por aqui! Cheguei antes do pior, só molhei um pouco o sapato.',
              'Tudo bem, sim. E você, precisa de uma mão com alguma coisa hoje?')
e('chuva-03', 'Normal no papel… mas eu vi gente chegando bem depois das nove. Dá pra ver a hora de cada um?',
              'Normal pra quem veio de carro, né? Quem depende de ônibus deve ter sofrido hoje.')
e('chuva-04', '6h12, Caio? Com essa chuva? Me conta a verdade: você chegou mesmo nesse horário?',
              'Será que o relógio do ponto tá adiantado? Ou você virou madrugador do nada?')
e('chuva-05', 'Tá bem, sim, só bem cansado. Dormiu no sofá do saguão e já tá trabalhando.',
              'Tá bem… mas ele me pediu pra não contar. Acho que ficou com vergonha, Renata.')
e('chuva-06', 'E se o talvez virar amanhã? Tem algum plano B pra segurar o depósito até lá?',
              'Talvez quando, Sérgio? Hoje à tarde, amanhã, semana que vem?')
e('chuva-07', 'Pode deixar, Lourdes. Mas por que o seu crachá não marca? Tá com defeito?',
              'Quer que eu peça um crachá novo pra você? Assim ninguém precisa perguntar nada.')
e('chuva-08', 'Deve ser erro de cadastro. Pede pra Renata corrigir? Assim o ponto dela volta a marcar.',
              'Silva virou Siqueira? Será que foi só erro de digitação?')
e('chuva-09', 'Tudo bem, fica com você. Eu só não queria que ela ficasse sem marcar o ponto.',
              'Delicado como? Aconteceu alguma coisa com a Lourdes que eu deveria saber?')
e('chuva-10', 'Guarda essa lista, Camila. Na próxima chuva a gente já sabe por onde começar.',
              'Manda pra Renata? Ela vai gostar de saber quem ajudou quem hoje.')

# ---------------- Quem bebe o café do mês? ----------------
e('cafe-01', 'Nossa, Bia! E quanto é o normal pra um escritório do nosso tamanho?',
             'Será que não é defeito na máquina, gastando cápsula à toa?')
e('cafe-02', 'Legal, Diego! Mas quem foi que respondeu essa enquete?',
             'Bacana! E quantas pessoas responderam, no total?')
e('cafe-03', 'Pode deixar, Tereza. Faço a conta e te mando ainda hoje.',
             'Você quer o valor total ou dividido por pessoa?')
e('cafe-04', '180 numa semana só? O que aconteceu de diferente na semana 3?',
             'Será que não foi lançamento repetido, como aconteceu com as bombonas?')
e('cafe-05', 'Parabéns pelos contratos, Roberto! Mas quantos cafés saem por reunião?',
             'E os três clientes fecharam mesmo, ou só tomaram o café?')
e('cafe-06', 'Faz sentido, Bia. E como a gente separa o café das reuniões na prática?',
             'Você já viu isso funcionar em outros escritórios que você atende?')
e('cafe-07', 'Às sete? Você costuma tomar café cedinho assim, Lourdes?',
             'Barulho estranho, de máquina com defeito? Ou de alguém usando?')
e('cafe-08', 'Às 6h50, antes do prédio abrir? Quem tem chave pra entrar tão cedo?',
             'Será que o contador não tá errado, igual o relógio da copiadora?')
e('cafe-09', 'Problema nenhum, seu Arnaldo. Só apareceu na conta, e eu queria entender.',
             'Imagina! Se o senhor preferir, eu tiro o seu café da conta do mês.')
e('cafe-10', 'Que notícia boa, Bia! Vamos manter essa conferência todo mês?',
             'Manda esse relatório pra Tereza? Ela vai gostar de ver a conta fechando.')

# ---------------- relatorio_final_v7_AGORA_VAI (rede) ----------------
e('rede-01', 'Quarenta vezes?! Quer que eu procure os arquivos duplicados pra gente liberar espaço?',
             'Socorro mesmo. Qual pasta tá pior? Começo por ela.')
e('rede-02', 'Boa, Bianca! Mas como você sabe que essa é a versão certa?',
             'Ótimo! Move pra pasta oficial, pra ninguém perder de novo?')
e('rede-03', 'Calma, Roberto. Do que você precisa nesse relatório? Te ajudo a achar.',
             'Fica tranquilo: tá tudo na pasta oficial agora, organizado.')
e('rede-04', 'Melhor não abrir, Marcos. Vamos perguntar pra alguém antes de mexer.',
             'Dono: admin? Quem é esse admin, afinal?')
e('rede-05', 'Haha, Caio, mas ninguém abre esse baú, combinado?',
             'E se lá dentro tiver dado sensível, de cliente ou de alguém daqui?')
e('rede-06', 'Então a pasta fica onde está, quietinha. Ele pediu mais alguma coisa?',
             'Ele falou se tem dado de cliente lá dentro?')
e('rede-07', 'Que limpeza, Marcos! Tem como criar uma regra pra isso não voltar?',
             'Boa! Guarda a lista do que foi apagado, vai que alguém reclama.')
e('rede-08', 'O guia ficou ótimo, Bianca! Só tira o emoji e mantém o padrão, pode ser?',
             'Adorei. Manda pro time todo começar a usar?')
e('rede-09', 'Computador preto? Que computador é esse, Lourdes? Nunca vi.',
             'A noite toda? Você já avisou o Marcos sobre isso?')
e('rede-10', 'Servidor esquecido? Anota pra ver com calma depois, Marcos.',
             'Um servidor que ninguém lembrava? Quer ajuda pra descobrir o que ele faz?')

# ---------------- A sala que gasta luz de madrugada (energia) ----------------
e('energia-01', 'Vou comparar com o mesmo mês do ano passado, assim a gente compara igual com igual.',
                'Esses 18% são no valor da conta ou no consumo de energia? Faz diferença.')
e('energia-02', 'Como se tivesse gente trabalhando? Em que horário isso acontece, Davi?',
                'Dá pra saber se é algum circuito específico?')
e('energia-03', 'Ligado desde 2014? E o que esse servidor faz, Marcos?',
                'Tem alguma documentação dele? Qualquer anotação já ajuda.')
e('energia-04', 'E desses 8%, quanto o servidor da sala dos fundos explica?',
                'Quer que eu te mande isso num gráfico, pra ficar mais fácil de ver?')
e('energia-05', 'Um aquecedor ligado pra manter seco? Quem ligou isso, Davi?',
                'Dá pra desligar o aquecedor sem prejudicar o servidor?')
e('energia-06', 'Que história bonita, seu Arnaldo. Dá pra manter o servidor sem o aquecedor do lado?',
                'E se a gente guardasse o site de outro jeito, sem gastar tanta luz?')
e('energia-07', 'Boa ideia, Marcos. Leva a proposta pro Arnaldo?',
                'Gostei. Só testa direitinho antes de desligar, pra não perder nada.')
e('energia-08', 'Haha, mas não espalha, Caio. O site é especial pra ele.',
                'Quatro mil visitas? Quem visitou tantas vezes um site que ninguém acessa?')
e('energia-09', 'Que diferença! Registra o antes e o depois, pra gente comparar certinho.',
                'Ótimo, Davi. Vamos conferir na próxima conta se caiu mesmo.')
e('energia-10', 'Fico feliz, Tereza! Posso acompanhar essa conta todo mês?',
                'Obrigado pela parceria, Tereza. Foi bom resolver isso junto com você.')

# ---------------- O Sr. Otávio nunca vem (visitas) ----------------
e('visitas-01', 'Qual das duas entrou primeiro na agenda, Lúcia?',
                'Tem alguma outra sala livre nesse horário, pra ninguém ficar sem?')
e('visitas-02', 'Já que é a mesma empresa, junta todo mundo numa sala só?',
                'Mesma empresa? Como foi que marcaram a mesma reunião duas vezes?')
e('visitas-03', 'Cinco anos e ele nunca veio? Quem marcou essa reunião, Lúcia?',
                'Já que ele nunca vem, dá pra liberar a sala nesses dias?')
e('visitas-04', 'Vamos conferir no cadastro de visitantes? Se ele veio, deve estar lá.',
                'Será que não é reunião online, por isso ninguém vê ele chegar?')
e('visitas-05', 'Calma, Roberto. Que tal usar a sala 5 nesse dia?',
                'Antes de tirar a reserva, pergunta pro Arnaldo? A reunião é dele.')
e('visitas-06', 'Então a reunião do dia 15 é… o jeito dele de lembrar do sócio?',
                'Ninguém aqui sabia disso, Renata?',
                'Espera… a Lourdes chegou logo depois que o Otávio faleceu?')
e('visitas-07', 'Perfeito, Lúcia. Do jeito mais discreto possível.',
                'Ótimo. Avisa a recepção também, pra ninguém marcar nada por cima?')
e('visitas-08', 'Com dois cafés… Deixa ele em paz, Camila. Esse momento é dele.',
                'Alguém tinha marcado a sala pra hoje? Precisa de ajuda pra remanejar?')
e('visitas-09', 'Ótima regra. E como fica a reunião do dia 15 nisso?',
                'Manda esse padrão pra todo mundo usar, Lúcia?')
e('visitas-10', 'Foi um prazer, seu Arnaldo. Ele devia ser uma pessoa especial.',
                'Fico feliz em ter ajudado. Obrigado por confiar em mim.')

# ---------------- Quem segura a fila? (equipe) ----------------
e('equipe-01', 'Quer que eu monte um quadro por responsável? Assim todo mundo vê quem pega o quê.',
               'Antes de tudo: por onde chegam esses pedidos hoje?')
e('equipe-02', '31? Que puxado, Caio. Quantos você consegue fechar por dia?',
               'E se você dividisse alguns com a Bianca, que tá com só 4?')
e('equipe-03', 'É rápido mesmo, Bianca, mas assim ninguém vê o quanto você trabalha.',
               'Interessante. E quantos pedidos você resolve assim por dia?')
e('equipe-04', 'Pois é, Patrícia. Às vezes os números contam outra história.',
               'Será que ela registra no sistema o que resolve? Senão não aparece.')
e('equipe-05', 'Que tal um limite de 10 pedidos abertos por pessoa?',
               'Coitado. Quanto ele aguenta, de verdade, sem se esgotar?')
e('equipe-06', 'Pode ficar feio, mas agora o seu trabalho aparece no relatório!',
               'Ótimo, Bianca! No meio de tanta linha, tinha pedido repetido?')
e('equipe-07', 'Uma pasta oficial já resolve parte disso, né, Sérgio?',
               'E quanto tempo a gente perde por semana procurando arquivo?')
e('equipe-08', 'Que bom, Caio! Você merece esse almoço sentado.',
               'Agora é manter abaixo de 10, combinado? Se apertar, avisa.')
e('equipe-09', 'Que lindo isso, Lourdes. A Bianca merecia saber que você reparou.',
               'Por que você não fala pra ela? Elogio seu assusta?')
e('equipe-10', 'Ótima escolha! Ninguém conhece o arquivo como ela.',
               'Agora é manter o quadro vivo, pra fila não voltar a crescer.')

# ---------------- Quase quarenta, um bolo e uma foto (evento) ----------------
e('evento-01', 'Gostei da ideia, Diego! Mas qual é o orçamento pra essa festa?',
               'Animado! E quantas pessoas você imagina que vêm?')
e('evento-02', 'Faço três cenários pra você, do mais simples ao mais caprichado.',
               'Antes de calcular: quantas pessoas já confirmaram presença?')
e('evento-03', 'Na prática, o talvez costuma ser metade, Diego. Melhor contar assim.',
               'Tem histórico de outros eventos? A gente vê quantos vieram de verdade.')
e('evento-04', 'Fechado, dia 16, sexta, às 17h. Já anoto aqui.',
               'Por que dia 15 não, Lúcia?')
e('evento-05', 'Boa, Roberto! Mas quantos clientes você pretende trazer?',
               'Legal, só combina com o Diego antes, pra ele contar no orçamento.')
e('evento-06', 'Anotado, seu Arnaldo: sem discurso e sem homenagem. Só café e a turma toda.',
               'Combinado! Mas um bolinho pode ter, né?')
e('evento-07', 'Se ele disse que não quer, melhor respeitar, Camila.',
               'E quem tem essas fotos antigas dele?')
e('evento-08', 'Uma moça de costas? Quem é ela, Lourdes?',
               'Que foto especial. Você empresta pro álbum? A gente cuida bem dela.')
e('evento-09', 'Que acerto, Diego! Bem no meio do que a gente esperava.',
               'Manda o fechamento pra Tereza? Ela vai gostar de ver a conta.')
e('evento-10', 'Foi a Lourdes que trouxe a foto, seu Arnaldo.',
               'Prefiro não dizer quem trouxe. Acho que essa pessoa quer ficar quieta.')

# ---------------- LS Serviços (fornecedores) ----------------
e('fornecedores-01', 'Vou cruzar pelo número da nota, que é mais seguro que pelo valor.',
                     'Cinco sem nota… De quais fornecedores são esses pagamentos?')
e('fornecedores-02', 'Acontece, Gilberto. Qual das duas notas é a certa?',
                     'Sem problema. Manda a nota corrigida que a gente acerta aqui.')
e('fornecedores-03', 'Tudo bem, Vera. Corrige a nota e reenvia pra gente?',
                     'Isso já aconteceu antes com outras notas suas?')
e('fornecedores-04', 'Desde 2009 e sem contrato? Vou procurar no arquivo antigo.',
                     'E esse depósito vai pra qual conta, Tereza?')
e('fornecedores-05', '"Cuidar do que precisar"? Tem mais algum detalhe nesse contrato?',
                     'Mostra pra Tereza? Ela tá tentando entender esse pagamento.')
e('fornecedores-06', 'Obrigado pelo cuidado, Davi! Faz toda a diferença.',
                     'Ótimo! Só confere o número do pedido pra mim também?')
e('fornecedores-07', 'Entendido, Renata. Registro como pagamento autorizado.',
                     'Tudo bem. Só por curiosidade: é alguém aqui de dentro?')
e('fornecedores-08', 'Ainda bem que você viu, Omar! Mas quem autoriza esse gasto é o Sérgio.',
                     'Boa! Tem foto do antes e do depois, pra registrar?')
e('fornecedores-09', 'Tudo batido! E como ficou a LS Serviços nisso?',
                     'Que trabalho bonito, Tereza. Isso vira regra daqui pra frente?')
e('fornecedores-10', 'Pode ficar tranquila, Lourdes. Tava tudo certo com o contrato.',
                     'Por acaso você conhece a LS Serviços, Lourdes?')

# ---------------- A sala que ainda não existe (expansao) ----------------
e('expansao-01', 'Te mando área, custo e uso, em três linhas, como você gosta.',
                 'Antes: quantas pessoas você quer que caibam lá?')
e('expansao-02', 'Quarenta caixas? E o que tem dentro delas, Sérgio?',
                 'Se a gente esvaziar a sala, pra onde iriam essas caixas?')
e('expansao-03', 'Vou fazer a projeção com o histórico, pra ver se a equipe cresce mesmo.',
                 'E quem garante que a equipe vai crescer o suficiente?')
e('expansao-04', 'Que bom, Roberto! Mas cliente quase fechado eu conto pela metade, tá?',
                 'Me manda os três clientes com a data provável de fechamento?')
e('expansao-05', 'Oi, Helena! Tô contando gente que precisa de mesa. E como tá seu pai?',
                 'Oi, Helena, que bom ter notícia sua! Tô contando a receita que paga a mesa.')
e('expansao-06', 'E se a gente digitalizar tudo e guardar os originais, seu Arnaldo?',
                 'Ninguém quer jogar nada fora. Tem outro lugar onde elas possam ficar?')
e('expansao-07', 'Que achado, Bianca! Mostra pro Arnaldo?',
                 'Que lindo. Dá pra organizar os cadernos por ano?')
e('expansao-08', 'O risco é a gente crescer menos que as quatro contratações.',
                 'E se a gente fizesse um piloto antes da reforma toda?')
e('expansao-09', 'Uma janela? Não sabia, Lourdes! Ninguém nunca comentou.',
                 'Você vai sentir falta daquela sala quieta?')
e('expansao-10', 'Ficou ótimo, Sérgio! Marca a revisão de 6 meses na agenda?',
                 'Que bonito. E quem faz a primeira reunião lá?')

# ---------------- A dona Cida (cliente) ----------------
e('cliente-01', 'Vou olhar as notas uma por uma. Uma média bonita pode esconder quem saiu.',
                '30 anos de cliente… Ela disse por que cancelou?')
e('cliente-02', 'Ou ama ou odeia… Quem são esses 8% que deram nota 1?',
                'Cruza as notas com o canal de contato? Pode estar aí a diferença.')
e('cliente-03', 'Numa mesa vazia? Quantas ligações a gente perdeu, Patrícia?',
                'E quem atendia esse telefone antes de ficar vazio?')
e('cliente-04', 'Que carinho, Lúcia. Ela é cliente desde quando?',
                'Dá pra ligar pra ela e tentar trazer de volta?')
e('cliente-05', 'Pequena? Ela indica uns 40 clientes antigos, Roberto.',
                'Quanto será que ela comprou em 30 anos? Vou somar.')
e('cliente-06', 'Te mando o telefone dela agora, seu Arnaldo.',
                'Quer ver os números dela antes de ligar?')
e('cliente-07', 'Que notícia boa! Põe o telefone no quadro de filas, pra ter dono?',
                'Ela merece. Quem aqui pode atender esse telefone?')
e('cliente-08', 'Haha, que fofa. Registra só o pedido, a novela fica entre vocês.',
                'Que bom, Camila! Dá pra medir quanto tempo ela esperou pra ser atendida?')
e('cliente-09', 'Que virada, Caio! Manda o gráfico separado por canal?',
                'Ótimo! Ainda tem alguém reclamando do telefone?')
e('cliente-10', 'Que amor! Divide o bolo com o time todo, foi trabalho de todo mundo.',
                'Que lindo. Guarda um pedaço pra Camila, que atendeu ela?')

# ---------------- O anexo que não devia circular (sigilo) ----------------
e('sigilo-01', 'Boa, Marcos. Puxa o registro de quem abriu, pra gente saber o tamanho do estrago.',
               'Bloqueou a tempo, ainda bem. Quem enviou?')
e('sigilo-02', 'Conta comigo, Renata. Te mando só o que o registro mostrar, sem fofoca.',
               'Claro. E como a gente avisa a equipe sem criar pânico?')
e('sigilo-03', 'Calma, Roberto, ninguém tá te acusando. Seu computador ficou desbloqueado?',
               'Você tem acesso à pasta do RH, por acaso?')
e('sigilo-04', 'E quem passou pela mesa do Roberto nesse horário?',
               'Quantas pessoas acessavam a planilha de salários sem precisar?')
e('sigilo-05', 'Interessante. Testa com um arquivo falso pra ver se é isso mesmo?',
               'Faz sentido. E quem criou esse atalho?')
e('sigilo-06', 'Obrigado por contar, Roberto. Agora conta isso pra Renata também.',
               'E por que você tinha acesso à planilha do RH?')
e('sigilo-07', 'Obrigado, Lourdes. Entrega pra Renata, por favor?',
               'Como você soube que era importante, se não leu?')
e('sigilo-08', 'Que tal revisar esses acessos a cada seis meses?',
               'Registra quem tinha acesso e por quê? Vai ajudar na próxima revisão.')
e('sigilo-09', 'Era o certo a fazer, Renata. Você cuidou disso muito bem.',
               'Que bom. Precisa de mais alguma coisa minha?')
e('sigilo-10', 'Justo, Eduardo. Regra clara pra todo mundo.',
               'Ótimo. Quem comunica a regra pra equipe?')

# ---------------- A pasta do Arnaldo (memoria) ----------------
e('memoria-01', 'Obrigado pela confiança, seu Arnaldo. Abro junto com o Marcos.',
                'Fico honrado. O que tem guardado nessa pasta?')
e('memoria-02', 'Pelo jeito, ele também guardava as versões no nome do arquivo.',
                'Vamos organizar pela data escrita no caderno?')
e('memoria-03', 'Era cruzeiro, Bianca, a moeda da época. Milhões valiam bem menos.',
                'Compara com o valor corrigido pela inflação, pra ver de verdade?')
e('memoria-04', 'Faço em três passos e te mostro cada um, Tereza.',
                'Você prefere comparar por cliente ou pelo total?')
e('memoria-05', 'Oi, Helena! O que mais me surpreendeu foi a queda de 1995. E seu pai, melhorando?',
                'Que bom ter notícia sua, Helena! O valor por cliente quase não mudou em 30 anos.')
e('memoria-06', 'Uma moça salvou os cadernos? Quem era ela, seu Arnaldo?',
                'Então foram os cadernos que salvaram a empresa?')
e('memoria-07', 'Melhor não comentar isso com ninguém, Bianca. Por enquanto.',
                'Será que esse valor bate com algum pagamento que a gente faz hoje?')
e('memoria-08', 'Estamos cuidando com carinho, Lourdes. Pode ficar tranquila.',
                'Você conhece esses cadernos, Lourdes?')
e('memoria-09', 'Combinado. A página de 1995 fica com uma senha só sua.',
                'E se tudo ficasse no arquivo da Bianca, que cuida tão bem dele?')
e('memoria-10', 'Obrigado, Helena. Mas tive muita ajuda nesse caminho.',
                'Obrigado! Será que dá pra usar isso no Horizonte?')

# ---------------- O pacote (fechamento) ----------------
e('fechamento-01', 'Faço uma lista do que fecha hoje e do que pode esperar janeiro.',
                   'Com tanta coisa, o que é mais urgente, Lúcia?')
e('fechamento-02', 'Que capricho, Camila! Pode fechar o checklist da recepção.',
                   'Chocolate escondido? Quem será que escondeu?')
e('fechamento-03', 'Ótimo, Marcos. Testa a restauração antes das férias?',
                   'Tudo duplicado, ótimo. E quem tem a senha desse backup?')
e('fechamento-04', 'Você merece descansar, Sérgio. Boas férias!',
                   'E vai ficar alguém de plantão enquanto todo mundo tá fora?')
e('fechamento-05', 'Ficou lindo, Diego! Manda pro Arnaldo?',
                   'Ficou ótimo! Os números do vídeo estão conferidos?')
e('fechamento-06', 'Pequeno, mas honesto. Esse é o melhor bônus que tem.',
                   'Que bom, Tereza! E quem decide como o bônus é dividido?')
e('fechamento-07', 'Pode deixar os post-its, Bianca. Eles são a sua cara.',
                   'Sério, Bianca: você é a melhor arquivista daqui.')
e('fechamento-08', 'Tem coisa boa vindo em janeiro, Caio. Pode esperar.',
                   'Agora é descansar! O que você vai fazer nas férias?')
e('fechamento-09', 'Até janeiro, seu Arnaldo. Boas festas pro senhor.',
                   'Obrigado pela confiança, seu Arnaldo. Significou muito.')
e('fechamento-10', 'Que pacote, Lourdes?',
                   'Que bom, Lourdes. Precisa de alguma coisa?')

# ---------------- De onde eu vim (passado) ----------------
e('passado-0-1', 'Vou sim, mãe. Separa o caderno de vendas que eu dou uma olhada.',
                 'Manda um print do erro, mãe, que eu tento resolver daqui.')
e('passado-0-2', 'Mexo com dados, mãe. É diferente de consertar computador.',
                 'Fala que sim, mãe. É mais fácil do que explicar.')
e('passado-0-3', 'Ainda não, mãe. Domingo eu monto um pra loja.',
                 'Fala que a loja tem um caderno muito bem organizado.')
e('passado-0-4', 'Ainda não, mãe, mas tô aprendendo muito.',
                 'Fala pra ela que eu sou analista de dados.')
e('passado-1-1', 'Acredito, Clóvis. Eu mesmo fazia esse relatório na mão.',
                 'Na mão ainda? Dá pra automatizar isso numa tarde.')
e('passado-1-2', 'Foi coragem, mas também foi medo de nunca tentar.',
                 'Fala pra eles que eu tô gostando muito daqui.')
e('passado-1-3', 'Calma, Clóvis. Manda a planilha que eu dou uma olhada.',
                 'Desfaz tudo e testa a fórmula numa cópia primeiro.')
e('passado-1-4', 'Conheço alguém bom pra vaga. Te passo o contato.',
                 'Pede pra pessoa fazer um teste com dado de verdade.')
e('passado-2-1', 'Pede pra ele desligar e ligar de novo. Sempre funciona.',
                 'Fala pra ele que eu me aposentei do suporte, Jonas.')
e('passado-2-2', 'Começa pelo SELECT, FROM e WHERE. Nessa ordem.',
                 'Começa pelo que você quer descobrir. O comando vem depois.')
e('passado-2-3', 'Clica em "esqueci a senha", Jonas. Tá ali embaixo.',
                 'De novo, Jonas? Hoje eu cobro, hein.')
e('passado-2-4', 'Zero linhas? Confere o WHERE, deve estar filtrando demais.',
                 'Calma, zero linhas também é uma resposta.')
e('passado-3-1', 'Conta de novo a prateleira 4, Valdir. É sempre ela.',
                 'Confere se não lançaram a mesma caixa duas vezes.')
e('passado-3-2', 'Só pra visitar, Valdir. Mas manda um abraço pra ele.',
                 'Fala que agora eu confiro tudo duas vezes antes de entregar.')
e('passado-3-3', 'Começa pela coluna de saldo, que ela diz muita coisa.',
                 'Manda um print do relatório que eu te explico.')
e('passado-3-4', 'Vou sim! Levo o refri, pode contar comigo.',
                 'Não vou conseguir, mas manda foto pra eu matar a saudade.')
e('passado-4-1', 'Topo, Marta! Mas vou contar do jeito que foi, sem slide perfeito.',
                 'Topo, mas fico com um pouco de vergonha…')
e('passado-4-2', 'Que bom que gostaram! Pode mandar o currículo, sim.',
                 'Fala pra ele entregar no prazo e melhorar depois.')
e('passado-4-3', 'Precisa ser curioso. A conta vem depois, com o tempo.',
                 'Precisa saber desconfiar do número que aparece.')
e('passado-4-4', 'Vou, sim. E vou contar dos meus erros, que ensinam mais.',
                 'Vou, mas só se for depois do expediente.')
e('passado-5-1', 'Serve muito, Hélio. Só que o dado vem bem bagunçado.',
                 'Serve até pra descobrir que ninguém salva a versão certa.')
e('passado-5-2', 'Por enquanto, tô aprendendo muito aqui na empresa.',
                 'Penso, sim. Mas quero estudar com dado de verdade.')
e('passado-5-3', 'Clássico, Hélio. Parece crise, mas a diferença é de 2%.',
                 'Manda pra turma achar o erro. É um ótimo exercício.')
e('passado-5-4', 'Topo, Hélio! Só não posso expor a empresa.',
                 'Topo, mas só se eu puder escrever de um jeito simples.')
e('passado-6-1', 'Ainda com 40 abas, Sônia? Força aí, guerreira.',
                 'Te mando um script que junta todas as abas de uma vez.')
e('passado-6-2', 'Chorar de alegria vale, Sônia! Que orgulho.',
                 'Que bom! Agora confere com o mês passado, pra garantir.')
e('passado-6-3', 'Pode contar que foi o script. Ou não, tanto faz.',
                 'Agora documenta o passo a passo, pra qualquer um conseguir.')
e('passado-6-4', 'Sexta tá ótimo, Sônia. E você paga, combinado?',
                 'Sexta, mas só se a gente não falar de planilha.')
e('passado-7-1', 'Parabéns, Lívia! E as vendas, subiram também?',
                 'Que legal! Esse recorde foi em qual período?')
e('passado-7-2', 'Bonitos não, Lívia. Os números precisam ser verdadeiros.',
                 'Diz pra ele que eu tô muito feliz aqui.')
e('passado-7-3', 'Três pessoas a mais? De quantas no total?',
                 'Roda mais uma semana antes de decidir, Lívia.')
e('passado-7-4', 'Silêncio bom ou silêncio ruim?',
                 'Bem-vinda ao lado dos dados, Lívia!')

# As frases novas passam de 80 letras e o <select> antigo cortava o texto. Agora cada resposta é um
# cartão que quebra linha; clicar escolhe (fica verde) e "Enviar" manda a escolhida.
SEL_A = ("<select class=\"zap-escolha\" data-zap-escolha aria-label=\"Escolha a resposta\">${e.choices.map((c,i)=>`<option value=\"${esc(c.id)}\" "
         "${i===zapVariant%e.choices.length?'selected':''}>${esc(c.text)}</option>`).join('')}</select>")
SEL_B = ("<div class=\"zap-opcoes\" role=\"radiogroup\" aria-label=\"Escolha a resposta\">${e.choices.map((c,i)=>`<button type=\"button\" "
         "class=\"zap-opcao${i===zapVariant%e.choices.length?' on':''}\" role=\"radio\" aria-checked=\"${i===zapVariant%e.choices.length}\" "
         "data-zap-opcao=\"${i}\">${esc(c.text)}</button>`).join('')}</div>")
DICA_A = "<small>Escolha a resposta no menu e clique em Enviar</small>"
DICA_B = "<small>Escolha uma resposta e clique em Enviar</small>"
CSS_A = ".zap-escolha{width:100%;"
CSS_B = (".zap-opcoes{display:flex;flex-direction:column;gap:8px;margin:10px 0 12px}"
         ".zap-opcao{text-align:left;padding:10px 13px;border:1px solid #b9cdb3;border-radius:11px;background:#f4f9f1;font:inherit;font-size:14px;"
         "line-height:1.45;color:#24331f;cursor:pointer;white-space:normal}"
         ".zap-opcao:hover{border-color:#7f9f78}.zap-opcao.on{background:#dcebcf;border-color:#5f8460;box-shadow:inset 4px 0 0 #5f8460}"
         ".zap-opcao:focus-visible{outline:2px solid #5f8460;outline-offset:1px}" + CSS_A)
MENU_A = "<script id=\"hc-zap-menu\">"
MENU_B = (MENU_A + "document.addEventListener('click',e=>{const b=e.target.closest?.('[data-zap-opcao]');if(!b)return;"
          "zapVariant=+b.dataset.zapOpcao||0;render();zapScroll();});   /* [1.6.0] cartões de resposta */\n")

MARCA = "/* Offline story state machine. Uses game minutes, never wall-clock deadlines. */"


def aplicar(h):
    js = ("/* [1.6.0] escolhas do jogador reescritas (hookzap_escolhas_160.py) */\n"
          "try{const HC_ESC=" + json.dumps(E, ensure_ascii=False) + ";"
          "for(const a of zapCatalog.arcs||[])for(const ev of a.events||[]){const n=HC_ESC[ev.id];if(!n)continue;"
          "for(const c of ev.choices||[])if(n[c.id])c.text=n[c.id];}}catch(e){console.warn('[1.6.0] escolhas',e);}\n")
    h = hcmod.trocar(h, MARCA, js + MARCA, 'HookZap: escolhas novas')
    h = hcmod.trocar(h, SEL_A, SEL_B, 'HookZap: cartões de resposta')
    h = hcmod.trocar(h, DICA_A, DICA_B, 'HookZap: dica dos cartões')
    h = hcmod.trocar(h, CSS_A, CSS_B, 'HookZap: estilo dos cartões')
    h = hcmod.trocar(h, MENU_A, MENU_B, 'HookZap: clique nos cartões')
    return h
