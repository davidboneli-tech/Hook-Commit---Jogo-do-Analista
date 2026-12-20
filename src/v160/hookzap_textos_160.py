"""HookZap · textos novos das 16 histórias (18/12/2026).

Pedido do David: tom profissional mas caloroso, companheiro, fluido, sem textão
(01_documentacao/amostra_tom_das_falas.md). E sem trocadilho com o tema do jogo
("média", "análise", "número honesto"...) quando o assunto não pede.
O sofá onde o Caio dorme é o do saguão (perto da máquina de venda), não o da copa.

Formato de cada mensagem:
  't'  = texto que o colega manda
  'a', 'b', 'c' = resposta do colega à escolha; ou (nova fala do jogador, resposta)
  'la', 'lb' = recado repassado (relay) depois da escolha a / b
Escolha não citada fica como está. Os detalhes da trama (nomes, datas, iniciais, fita,
caneta vermelha, LS Serviços) continuam exatamente iguais.

Aplicação: um trecho de JS logo depois do catálogo troca os textos pelo id da mensagem.
Não muda a estrutura do HookZap nem o save.
"""
import json
import hcmod

N = {}

def m(id, t, **k):
    N[id] = dict(t=t, **k)

# ---------------- A bombona de sexta (água) · H04 → N02 ----------------
m('agua-01', '{jogador}, a água do térreo acabou de novo. E eu juro que trocaram a bombona ontem!',
  a='Tem uma de reserva, o Sérgio já vai trocar. Mas ontem tinha duas, viu? Fiquei com a pulga atrás da orelha.',
  b='Ontem no fim da tarde. Eu anotei, porque eu anoto tudo mesmo.')
m('agua-02', 'Oi! Uma conta que não fecha: comprei 12 bombonas no mês. Pelo que a gente bebe, era pra sobrar 3. Não sobrou nenhuma.',
  a='Isso, cruza pra mim. Conta que não fecha eu não assino.',
  b='O Gilberto conta quando recolhe. Boa ideia, pergunta pra ele.')
m('agua-03', 'Bom dia! Assina aqui pra mim? Opa, espera: recolhi 9 cascos, mas o pedido fala 12. Cadê os outros 3?',
  a='A Camila vai olhar. Eu espero um pouquinho, só a rota é que não espera muito.',
  la='O Gilberto disse que faltam 3 cascos. Vou dar uma olhada no almoxarifado.',
  b='Pode ser. Casco vazio é igual pé de meia: some e ninguém sabe pra onde foi.')
m('agua-04', 'Achei uma parte do problema: anotei uma entrega duas vezes. Foi mal!',
  a='Feito, corrigido. Mas ainda falta bombona. Meu erro só explica metade.',
  b='Duas linhas iguais. Mesmo assim, ainda falta uma bombona inteira. Mistério.')
m('agua-05', 'Tá procurando bombona, é? Não procura nas sextas. Sexta ninguém vê nada.',
  a='Assim mesmo. Com licença, que o banheiro do segundo andar me espera.',
  b='Eu vejo chão. E chão não fala.')
m('agua-06', 'Anotei a hora das trocas, como prometi. Toda sexta, lá pelas 18h40, some uma bombona cheia. E ninguém registra.',
  a='A Lourdes e o Omar. E às vezes o Caio, jogando no celular antes de ir embora.',
  b='Pode deixar, sigo anotando quietinha. Tô adorando esse mistério.')
m('agua-07', 'Opa, beleza? Soube da bombona. Já aviso: não fui eu! Eu bebo da torneira, sou raiz.',
  a='Vi a Lourdes no elevador de serviço, com o carrinho. Mas ela tá sempre com o carrinho, né?',
  b='Ainda bem. Mas se quiser uma dica, dá uma olhada no elevador de serviço.')
m('agua-08', 'Achei 3 cascos vazios na garagem, limpinhos. Só tinha um resto de fita adesiva por dentro do gargalo, coisa de quem reaproveita. Alguém devolve certinho, só que pela porta errada.',
  a='Registrado. Pelo menos o casco volta. A água é que some.',
  b='Tem, mas aponta pra parede faz anos. Ninguém nunca arrumou.',
  c='Fita larga, dessas de embalagem. Grudada por dentro, onde ninguém olha. Vai entender.')
m('agua-09', 'Decidi uma coisa: controle simples daqui pra frente. Entrou, trocou, saiu. Uma linha por bombona.',
  a='Vira linha também: "saída sem destino". Pelo menos fica escrito, mesmo sem resposta.',
  b='A recepção registra a entrega e a operação registra a troca. Mais ninguém mexe.')
m('agua-10', 'Sexta passou e não sumiu nenhuma bombona! Mas tem uma coisa no bebedouro que eu prefiro te mostrar pessoalmente.',
  a='Traz um café. É coisa de ver, não de contar por mensagem.',
  b='Aconteceu. Mas não é fofoca, prometo. Te mostro na copa.')

# ---------------- A copiadora que imprime de madrugada · H09 → H12 ----------------
m('xerox-01', 'A copiadora travou de novo e não puxa o papel. Coitada, ela já tem problemas suficientes.',
  a='Abre sim. E manda o código que aparece no visor, não foto de papel amassado, tá?',
  b='Ela imprime sozinha de madrugada. E tem 14 anos de casa. Respeita a veterana.')
m('xerox-02', 'Oi, aqui é a Vera, da assistência técnica. Antes de eu ir até aí: qual código aparece no visor?',
  a='J-42, papel atolado, coisa simples. Mas o contador de páginas tá estranho.',
  b='Marca 300 páginas a mais que no mês passado. E ninguém aí imprime tanto assim.')
m('xerox-03', 'Confissão: mandei imprimir 3 vezes porque não saía. Apertei o botão igual doido.',
  a='Cancelei. Mas isso dá 3 páginas, não 300.',
  b='Tinha um trabalho das 3h12 da manhã. Usuário: "admin". Ninguém usa o admin.')
m('xerox-04', 'Olhei o histórico da copiadora: toda terça, às 3h12, saem 20 páginas. Sempre pelo usuário admin.',
  a='Ninguém. O prédio fecha às 22h. Pelo jeito a copiadora não sabe disso.',
  b='Hm, boa pergunta. Não tinha pensado nisso. Vou conferir.')
m('xerox-05', 'Resolvi metade do mistério: o relógio da máquina tá 6 horas atrasado. Nunca configuraram desde que ela chegou.',
  a='Isso! Horário de expediente. Um fantasma a menos.',
  b='Ajustado. Mas o usuário admin continua lá, imprimindo toda terça.')
m('xerox-06', 'Achei as impressões de terça! Tavam na bandeja do 2º andar, num envelope pardo. Amei o envelope, aliás.',
  a='Planilhas antigas e página de caderno escaneada. Bem vintage.',
  b='Guardei. Mas deu pra ver uma assinatura: "A. P.", de caneta vermelha.')
m('xerox-07', 'Descobri quem é o admin: um agendamento antigo do Arnaldo. Imprime o "resumo do mês" desde 2009.',
  a='Segundo a Lúcia, toda terça, com caneta vermelha na mão.',
  b='Não sem falar com ele antes. Tem coisa que não é defeito, é costume.')
m('xerox-08', 'O Arnaldo pediu pra manter a impressão de terça. Disse assim: "No papel eu enxergo o erro".',
  a='Mantido. Terça, 9h12. Ele já reclamou que atrasou um minuto, acredita?',
  b='Mandei por e-mail também. Ele imprimiu o e-mail.')
m('xerox-09', 'Tinha umas folhas de teste perto da copiadora. Separei pra você. Não li, viu? Eu nunca leio.',
  a='As de teste pode. Mas tinha uma folha de 1995 no meio. Essa eu devolvi pro envelope.',
  b='Tinha data. Data a gente vê sem ler.')
m('xerox-10', 'Copiadora liberada, relógio certo e fila limpa. E de quebra descobri que o admin é o dono da empresa.',
  a='Encerrado. No histórico escrevi: "o fantasma era o fuso horário".',
  b='Guardado. Coisa antiga é igual foto de família: às vezes feia, mas a gente guarda.')

# ---------------- O crachá das 6h12 (chuva) · H07 → H08, tudo no mesmo dia ----------------
m('chuva-01', 'Bom dia, {jogador}! Você viu essa chuva? Metade da equipe vai atrasar, e a outra metade vai chegar pingando 🌧️',
  a='Avisei! Ela remarcou duas antes de eu terminar a frase. Essa mulher é rápida.',
  b='Tem sete no achados e perdidos. Ninguém nunca volta pra buscar, então pode pegar sem culpa.')
m('chuva-02', 'Oi, {jogador}, tudo bem por aí? Com essa chuva, prefiro que cheguem atrasados, mas bem!',
  a='Que bom! Se alguém chegar encharcado, tem toalha aqui no RH, viu?',
  b='Pode sim. Me ajuda a ver quem ainda não chegou? Sem pressionar ninguém, só pra gente saber.')
m('chuva-03', 'Puxei o ponto de hoje por curiosidade. O horário de chegada deu 8h05, em média. Parece um dia normal, né?',
  a='Hm, boa pergunta. Dez chegaram 7h50 e oito chegaram só às 10h. Não teve nada de normal.',
  b='Pois é… pra quem pegou ônibus, o dia começou às 10h.')
m('chuva-04', 'Fato curioso do dia: segundo o ponto, eu cheguei às 6h12. Eu nem sabia que 6h12 existia 😅',
  a='Na real… dormi aqui. O ônibus parou ontem à noite e eu apaguei no sofá do saguão, do lado da máquina de venda.',
  b='Bem que eu queria. Mas não: dormi no sofá do saguão. Não conta pra ninguém, tá?')
m('chuva-05', '{jogador}, fiquei sabendo que o Caio passou a noite aqui por causa da chuva. Você sabe se ele tá bem?',
  a='Imaginei. Vou mandar ele pra casa ao meio-dia e ver com calma o transporte dele.',
  b='Relaxa, não é bronca nenhuma. É cuidado. Vou conversar com ele com jeitinho.')
m('chuva-06', 'Notícia do depósito: com a chuva, o caminhão do insumo atrasou. Liguei pro fornecedor e a resposta foi "talvez".',
  a='Tem o estoque da sala dos fundos, se ainda tiver alguma coisa lá. Faz tempo que ninguém confere.',
  b='Pois é, "talvez" não tem hora. E o depósito não funciona no talvez. Vou insistir.')
m('chuva-07', 'Oi, {jogador}. Se perguntarem, eu também cheguei cedinho hoje, viu? É que o meu crachá não marca.',
  a='Crachá velho, com o nome errado. Pedi pra trocar faz três anos, acredita?',
  b='Não precisa, não. Eu gosto de passar sem fazer barulho.')
m('chuva-08', 'Achei o motivo do crachá: o da Lourdes tá cadastrado como "L. Siqueira". Mas o sobrenome dela é Silva, né?',
  a='Pedi. A Renata disse que vai ver, mas fez uma cara meio estranha quando leu.',
  b='Siqueira e Silva? Teria que errar muita tecla pra isso, hein.')
m('chuva-09', 'Sobre o crachá da Lourdes: pode deixar comigo, tá? Às vezes nome é um assunto delicado pra pessoa.',
  a='Obrigada, {jogador}. Tem história que a gente não puxa pelo fio.',
  b='Não é nada com você, pode ficar em paz. Confia em mim nessa.')
m('chuva-10', 'Parou a chuva, finalmente ☀️ No fim, o que mais ajudou hoje foi a lista de quem precisou de uma mão.',
  a='Guardei! E devolvi seis guarda-chuvas. Sobrou um: preto, cabo de madeira, bordado "L.S.".',
  b='Mandei. Ela respondeu com um coração. Raridade, viu?')

# ---------------- Quem bebe o café do mês? · H08 → H11 ----------------
m('cafe-01', 'Oi, aqui é a Bia, das cafeteiras! Vocês gastaram 410 cápsulas no mês. Pra 20 pessoas, é café que não acaba mais.',
  a='Uns 250. Vocês estão no ritmo de agência em semana de entrega.',
  b='Testei, ela tá ótima. O problema é gente mesmo, não máquina.')
m('cafe-02', 'Fiz uma enquete no story: 92% amam o café daqui! Bombou!',
  a='Quem segue a conta… que é quem trabalha aqui… tomando café. Tá, entendi.',
  b='Treze. Mas 92%! …de treze pessoas.')
m('cafe-03', '410 cápsulas, é? Quanto isso custa? Me manda o valor, sem enfeite.',
  a='Separa por semana, por favor. Quero ver se é todo dia ou um dia só.',
  b='Por semana. Pessoa a gente não vigia.')
m('cafe-04', 'Separei o café por semana. Na semana 3 foram 180 cápsulas! Quase metade do mês.',
  a='Reunião do comercial com cliente todo santo dia. O Roberto.',
  b='Conferi, nada repetido. Foi café de verdade, bebido de verdade.')
m('cafe-05', 'Café é investimento! Cliente que toma café fecha contrato! Fechei três!',
  a='Uns… vinte? Eles levam pra viagem também. Oportunidade!',
  b='Fecharam dois. Um tomou o café e sumiu. Detalhe.')
m('cafe-06', 'Dica de quem cuida de muito escritório: café de reunião fica separado. Senão vira briga na copa.',
  a='Uma caixinha só do comercial. Contou, sabe quanto foi.',
  b='Em todos. Gente briga mais por café do que por salário, pode acreditar.')
m('cafe-07', 'A máquina da copa faz barulho às sete da manhã. Antes de todo mundo chegar.',
  a='Tomo um só, puro. Trago o meu de casa, enrolado no pano.',
  b='Barulho de gente que chega antes. Não sou eu, viu? Eu só ouço.')
m('cafe-08', 'Olhei o contador da cafeteira: alguém usa às 6h50, todo dia. Antes do prédio abrir. Bom dia, mistério.',
  a='O Arnaldo. E a Lourdes. Só os dois têm chave.',
  b='Aprendi com a copiadora: conferi o relógio. Tá certinho.')
m('cafe-09', 'O café das 6h50 sou eu. Desde 1994. Café, jornal e um tempo pra pensar. Algum problema?',
  a='Ótimo. Põe na conta do dono. Mas é um só, viu? O resto é do Roberto.',
  b='Não. Conta certa tem tudo. Até o café do velho.')
m('cafe-10', 'Mês novo: 260 cápsulas, com a caixinha do comercial separada. Quase chorei de emoção.',
  a='Combinado. Deixei uma cápsula de chocolate escondida, pra quem achar.',
  b='Mandei. Ela respondeu "ok". Isso é carinho, vindo dela?')

# ---------------- relatorio_final_v7_AGORA_VAI (rede) · H05 → H09 ----------------
m('rede-01', 'Socorro: o servidor tá 98% cheio. Alguém salvou o mesmo relatório 40 vezes.',
  a='Procura sim. Começa pelos que têm "final" no nome. Esses são os menos finais.',
  b='A do comercial. Tem um arquivo chamado "final_final_agora_vai_2".')
m('rede-02', 'Achei a versão certa do relatório de vendas! Tava numa pasta chamada "Cópia de Cópia de". Clássico.',
  a='É a mais nova, e o total bate com o e-mail da Tereza. De nada 💅',
  b='Movi. E renomeei também. Agora tem nome de gente.')
m('rede-03', 'Sumiram meus relatórios! Eu precisava da v3! Ou era a v5?',
  a='O total de março. …Que tá na versão da Bianca. Tá bom. Valeu!',
  b='Pasta oficial. Bonito. Vou fingir que sempre usei.')
m('rede-04', 'Achei uma pasta escondida no servidor: "NÃO ABRIR". 2 GB, criada em 2009. Dono: admin.',
  a='Concordo. Mas confesso que tô curioso.',
  b='Um usuário antigo, que ninguém usa faz anos. Pelo jeito, alguém usa.')
m('rede-05', 'A pasta NÃO ABRIR é tipo baú trancado de RPG. Todo mundo sabe que tem item lendário lá dentro.',
  a='Eu sei, eu sei. Só tô dizendo que no RPG quem não abre o baú fica sem o prêmio.',
  b='…Pensei agora nisso. É, melhor não. Não abro.')
m('rede-06', 'Perguntei da pasta pro Arnaldo. É dele. Disse: "Não tem nada pra vocês lá".',
  a='Fica. Mas ele pediu um backup. O resto ele mesmo cuida.',
  b='Ele disse que não. Que é "papel velho que virou computador".')
m('rede-07', 'Limpeza feita! O servidor foi de 98% pra 61%. Eram 1.200 arquivos repetidos.',
  a='Uma pasta oficial por setor. E versão fica no histórico, não no nome do arquivo.',
  b='Guardei. Se alguém chorar, eu tenho o recibo.')
m('rede-08', 'Fiz um guia de nomes pra pasta: setor_assunto_data. Fofo, né? Coloquei emoji.',
  a='Tirei. Coração partido, mas o padrão ficou.',
  b='Mandei. O Caio respondeu "conquista desbloqueada".')
m('rede-09', 'Aquele computador preto da sala dos fundos faz barulho a noite toda. Eu limpo em volta. Não encosto.',
  a='Um com uma luz verde. Tá lá desde que eu cheguei. Ninguém lembra dele. Eu lembro.',
  b='Avisei uma vez, em 2015. Ele disse "depois eu vejo".')
m('rede-10', 'Pasta limpa, backup feito e a NÃO ABRIR intacta. E… descobri um servidor que eu nem lembrava que existia.',
  a='Anotado no meu caderno do "depois". Ele tá ficando grosso.',
  b='Depois. Primeiro quero descobrir o que ele faz. Tô com medo.')

# ---------------- A sala que gasta luz de madrugada (energia) · H14 → H16 ----------------
m('energia-01', 'A conta de luz subiu 18%. Quero entender o porquê antes de culpar o ar-condicionado.',
  a='Isso. Comparar com o mês anterior seria comparar inverno com verão.',
  b='…Boa pergunta. A tarifa também subiu. Separa as duas coisas pra mim.')
m('energia-02', 'Oi, aqui é o Davi, da elétrica. Medi os quadros: o 2º andar gasta à noite como se tivesse gente trabalhando.',
  a='Das 22h às 6h, sem parar. É coisa ligada, não gente.',
  b='O circuito 14. Sala dos fundos. Aquela que ninguém usa.')
m('energia-03', 'Fui ver o circuito 14: tem um servidor lá. Ligado desde… 2014?',
  a='Ninguém sabe. Tenho medo de desligar e cair a internet do bairro.',
  b='Um post-it: "NÃO DESLIGAR – A.". De caneta vermelha.')
m('energia-04', 'Separei as duas coisas: a tarifa explica 10%. Os outros 8% são gasto novo. Ou velho que ninguém via.',
  a='Pela medição do Davi, uns 6%. Sobram 2% pro ar-condicionado.',
  b='Manda uma linha só. Tabela eu leio. Gráfico eu desconfio.')
m('energia-05', 'O servidor gasta pouco. O problema é um aquecedor velho do lado, ligado "pra manter seco".',
  a='Pela poeira, alguém em 2014. Pela etiqueta, "A. P.". Esse homem liga tudo.',
  b='Dá. O servidor nem precisa dele. Mas tem post-it. Melhor pedir autorização.')
m('energia-06', 'O servidor é meu. Roda o site da primeira loja. Kombi, caderno, 1987. Ninguém acessa. Eu acesso.',
  a='Dá. O aquecedor era pra mim, quando eu ficava lá pensando. Pode desligar.',
  b='Guardar como? …Me explica com calma. Sem pressa.')
m('energia-07', 'Proposta: copio o site pra um arquivo e desligo o servidor. O Arnaldo abre no computador dele, igualzinho.',
  a='Levei. Ele quer ver funcionando antes. Justo.',
  b='Testei. Abre igual. Até com a música horrível de fundo.')
m('energia-08', 'Vi o site da kombi. Contador de visitas: 4.112. Fonte Comic Sans. É arte pura.',
  a='Não espalho. Mas tirei print. Patrimônio da empresa.',
  b='Quase tudo do mesmo computador. O do Arnaldo. Toda terça.')
m('energia-09', 'Aquecedor e servidor desligados, site copiado. O gasto da noite caiu 70%.',
  a='Registrado. Mesma hora, mesmo quadro. Comparação justa.',
  la='Desligaram? Ah. Tá certo.',
  b='Combinado. A próxima conta de luz vai dizer.',
  lb='Desligaram? Ah. Tá certo.')
m('energia-10', 'Chegou a conta nova: menos 7%. E você me explicou tudo com conta feita, sem achismo. Eu reparo nisso.',
  a='Acompanha. E pedi pro Arnaldo não ligar mais nada sem post-it dos dois lados.',
  b='Eu que agradeço. Agora a sala dos fundos tá vazia. Alguém vai querer ela.')

# ---------------- O Sr. Otávio nunca vem (visitas) · H16 → N04 ----------------
m('visitas-01', 'Duas visitas marcadas na sala 3, às 10h. Dez é dez. Uma delas vai ter que mudar.',
  a='A do Roberto, por três minutos. Ele vai dizer que a dele é mais importante.',
  b='A 5. Tem eco, mas tem cadeira.')
m('visitas-02', 'Os dois visitantes chegaram juntos! Mesma empresa. Marcaram a mesma reunião duas vezes.',
  a='Juntei. Eles riram. O Roberto riu também, de nervoso.',
  b='Um marcou por e-mail, o outro por telefone. Ninguém conferiu.')
m('visitas-03', 'Revisando a agenda, achei uma reunião fixa todo dia 15, sala 3, com o "Sr. Otávio". Faz cinco anos. Ele nunca veio.',
  a='Repete todo mês. Quem criou foi o Arnaldo, e nunca cancelou.',
  b='Tentei uma vez. O Arnaldo pediu de volta. Com a voz baixinha.')
m('visitas-04', 'Nunca vi nenhum Otávio na portaria. Em três anos. E olha que eu vejo todo mundo.',
  a='Conferi. Nenhum Otávio. Mas todo dia 15 o Arnaldo entra sozinho na sala 3. Fica uma hora.',
  b='Lá não tem tela nem câmera. Só uma cadeira a mais.')
m('visitas-05', 'Preciso da sala 3 dia 15! Cliente grande! Esse Otávio nem existe!',
  a='A sala 5 tem eco! …Tá bom. Eco também é acústica.',
  b='Perguntei. Ele disse não. Primeira vez que vejo ele dizer não sem explicar.')
m('visitas-06', 'Vou te contar porque confio em você: Otávio era o sócio do Arnaldo. Faleceu em março de 2021. Foi o ano em que a Lourdes chegou, inclusive.',
  a='É o jeito dele. Uma hora por mês com o sócio. Deixa a sala pra ele.',
  b='Os antigos sabem. Agora você também. Guarda com carinho.',
  c='…Abril de 2021. Eu mesma fiz a ficha dela. Nunca tinha pensado nisso desse jeito.')
m('visitas-07', 'Vou marcar a sala 3 como "reservada – A." todo dia 15. Sem nome e sem explicação.',
  a='Feito. Nem o Roberto vai reclamar. Espero.',
  b='Avisei a Camila. Ela entendeu sem eu precisar explicar.')
m('visitas-08', 'Hoje é dia 15. O Arnaldo entrou na sala 3 com dois cafés.',
  a='Deixei. Fechei a porta devagarinho.',
  b='Precisava. Mandei pra 5. Ninguém reclamou do eco hoje.')
m('visitas-09', 'Regra nova na agenda: reunião só existe com responsável, sala e pauta. Os conflitos caíram bastante.',
  a='Tem responsável e sala. A pauta é dele.',
  b='Mandei. O Roberto marcou uma sem pauta em cinco minutos. Devolvi.')
m('visitas-10', 'Soube que você ajudou a guardar a sala do dia 15. O Otávio ia gostar de você. Ele adorava conta certa.',
  a='Vem tomar café comigo um dia. Às 6h50. Se aguentar.',
  b='Um dia te conto como a gente começou. Tem kombi, enchente e gente que salvou a gente.')

# ---------------- Quem segura a fila? (equipe) · H20 → H23 ----------------
m('equipe-01', 'A fila de pedidos internos tá com 63 abertos. E ninguém sabe quem pega o quê.',
  a='Faz, e rápido. A dona Cida já ligou duas vezes.',
  b='E-mail, corredor, WhatsApp e post-it. O post-it é o pior.')
m('equipe-02', 'Pelo quadro, eu tenho 31 pedidos. A Bianca tem 4. Tô no modo difícil aqui.',
  a='Uns 5. A Bianca fecha… peraí. Ela fecha 12?',
  b='Ia sugerir isso. Mas vi o quadro dela. Ela não precisa de ajuda. Eu é que preciso.')
m('equipe-03', 'Eu não pego pedido pelo sistema. Resolvo quando passo na mesa da pessoa. Mais rápido, né? E fofo.',
  a='Então eu trabalho e não conta? Que injustiça com meu look de produtividade.',
  b='Uns quinze. Arquivo, versão, contrato perdido. Eu acho tudo.')
m('equipe-04', 'Pelo quadro, a Bianca resolve mais pedido que todo mundo. E eu achando que ela só arrumava a franja.',
  a='Mostram. E me deixaram com vergonha. Vou conversar com ela.',
  b='Vou pedir. Uma linha por pedido, pra ela ganhar o crédito.')
m('equipe-05', 'O Caio tá com 31 pedidos e uma cara de zumbi. A gente precisa de limite por pessoa.',
  a='Combinado. Passou de 10, a gente redistribui. Sem herói.',
  b='Perguntei. Ele disse "tô de boa". A olheira disse outra coisa.')
m('equipe-06', 'Registrei tudo no sistema. Ficou feio de tanta linha. Mas é tudo meu.',
  a='Apareceu! A Patrícia mandou palminhas. Printei.',
  b='Seis. O Roberto pede a mesma coisa pra todo mundo. Juntei.')
m('equipe-07', 'Olhando o quadro, vi que 1 a cada 5 pedidos é "cadê o arquivo". Isso é jeito de trabalhar, não é culpa de ninguém.',
  a='Resolve. A Bianca já fez. Falta o povo usar.',
  b='Umas 9 horas por semana. Uma pessoa inteira na sexta.')
m('equipe-08', 'Fila redistribuída! Tô com 9. Hoje eu almocei sentado, acredita?',
  a='Valeu. Você chegou com a dica certa na hora certa.',
  b='Mantenho. Se passar, eu grito. Educadamente.')
m('equipe-09', 'A mesa da Bianca é a mais arrumada do andar. Ninguém percebe. Eu percebo tudo que é arrumado.',
  a='Fala você. Elogio meu assusta.',
  b='Eu falo pouco. Quando falo, o povo acha que é aviso.')
m('equipe-10', 'A fila tá em 22, e ninguém acima de 10. E a Bianca vai cuidar do arquivo oficial!',
  a='Ela aceitou. Disse: "finalmente reconheceram meu talento e meu cabelo".',
  b='Toda segunda, 9h. A Lúcia já marcou.')

# ---------------- Quase quarenta, um bolo e uma foto (evento) · H21 → H24 ----------------
m('evento-01', 'Ideia: festa de 39 anos da empresa! DJ, telão, influencer! Vai bombar!',
  a='Orçamento… é uma palavra forte. Vou ver com a Tereza.',
  b='Todo mundo! Uns 200? Chutei, confesso.')
m('evento-02', 'O Diego me mandou orçamento de festival. Quanto custa um bolo e um café? Começa por aí.',
  a='Pequeno, médio e "Diego". Gostei.',
  b='Nenhum. Por enquanto é sonho. E sonho não entra no caixa.')
m('evento-03', 'Fiz um formulário: 80 confirmaram! Tá, 30 escreveram "talvez". Talvez é sim, né?',
  a='Metade? Então uns 65. Menos telão, mais salgadinho.',
  b='No último, 50 confirmaram e vieram 38. Tá, entendi.')
m('evento-04', 'Data da festa: dia 15. Não. Dia 15 não. Fica dia 16, sexta, 17h. Dezessete é dezessete.',
  a='Fechado. Já reservei o térreo.',
  b='Porque não. Confia na agenda.')
m('evento-05', 'Vou trazer clientes pra festa! Networking! Oportunidade!',
  a='Dez? Quinze? Vinte? Me diz quantos que eu cumpro.',
  b='Combinei. Ele disse "bombou". Não sei se isso é um sim.')
m('evento-06', 'Ouvi falar de festa. Sem discurso, sem homenagem. Quero café bom e todo mundo junto.',
  a='E sem foto no telão. Principalmente a da kombi.',
  b='Bolo pode. De fubá. Igual o da dona Cida.')
m('evento-07', 'Segredo: querem fazer um vídeo com fotos antigas do Arnaldo. Mas ele disse que não quer.',
  a='Tá bom. Sem telão. Vamos fazer um álbum de papel, ele gosta de papel.',
  b='A Lúcia tem algumas. E a Lourdes disse que tem uma. Da enchente de 1995.')
m('evento-08', 'Tenho a foto. O Arnaldo com água no joelho, segurando uma caixa. Do lado, uma moça de costas.',
  a='Era uma moça. Foto boa é a que não mostra tudo.',
  b='Empresto. Mas devolve, tá? É a única coisa que eu trouxe de onde eu vim.')
m('evento-09', 'Contagem final: 71 pessoas! A gente esperava de 65 a 80. Acertamos, e sem DJ. Bombou de verdade.',
  a='Agora sempre vou olhar os eventos anteriores antes de chutar. Pelo menos no próximo.',
  b='Mandei. Gastamos 40% do primeiro orçamento. Ela mandou um joinha. Histórico.')
m('evento-10', 'Vi o álbum. Eu disse que não queria homenagem. Menti. Obrigado. E a foto da enchente… quem trouxe?',
  a='…Imaginei. Não conta pra ninguém que eu perguntei.',
  b='Tá certo. Algumas coisas voltam quando têm que voltar.')

# ---------------- LS Serviços (fornecedores) · H13 → H15 ----------------
m('fornecedores-01', 'Pagamentos do trimestre: 214. Notas fiscais: 209. São cinco pagamentos sem nota.',
  a='Isso. Pelo valor sozinho dá confusão. Pelo número da nota não.',
  b='Três conhecidos. E um que eu nunca ouvi falar: "LS Serviços".')
m('fornecedores-02', 'Oi, aqui é o Gilberto. A nota da água veio duplicada: mesmo número, valor diferente. Foi o sistema, não eu!',
  a='A menor. A outra cobra a taxa duas vezes.',
  b='Mandei. E pedi desculpa pelo sistema. Ele não pede.')
m('fornecedores-03', 'Aqui é a Vera. A nota da copiadora cobrou o rolete duas vezes. Uma peça, duas linhas. Me desculpa!',
  a='Corrigido. Agora o rolete custa o que ele custa.',
  b='Mês passado também. Vou ver se outros clientes pagaram em dobro. Ai.')
m('fornecedores-04', 'LS Serviços: R$ 380 todo mês, desde 2009. Sem contrato nenhum no sistema. Quem autorizou isso?',
  a='Procura com a Bianca. Ela acha até contrato de 1998.',
  b='Uma conta de pessoa física. Nome: "L. Siqueira".')
m('fornecedores-05', 'Achei o contrato da LS! De 2009, assinado pelo Arnaldo. Serviço: "cuidar do que precisar". Que vago. Amei.',
  a='Uma anotação na margem: "pela enchente". Só isso.',
  b='Mostrei. Ela ficou quieta. Tereza quieta é um acontecimento.')
m('fornecedores-06', 'A nota da elétrica tá certinha, só pra constar. Eu confiro duas vezes antes de mandar.',
  a='Só quero receber no prazo. Brincadeira. Mas é sério.',
  b='Conferido. Bateu. Pode pagar sem medo.')
m('fornecedores-07', 'A Tereza me perguntou da LS. É do Arnaldo. O pagamento é certo e autorizado. Não precisa investigar.',
  a='Registra, junto com o contrato que a Bianca achou.',
  b='É alguém a quem ele deve. Mais que dinheiro. Deixa assim.')
m('fornecedores-08', 'Opa! Mandei a nota do conserto do telhado. Ninguém pediu, mas ia chover dentro.',
  a='Ele autorizou. Disse que foi o único gasto sem reunião que aprovou feliz.',
  b='O antes tem uma bacia. O depois tem telhado.')
m('fornecedores-09', 'Tudo batido: 214 pagamentos, 214 notas ou contratos. E duas cobranças em dobro devolvidas.',
  a='Autorizada, com contrato. A contabilidade fechou. O resto… não é comigo.',
  b='Vira: sem nota ou contrato, não paga. Nem o Arnaldo.')
m('fornecedores-10', 'Ouvi dizer que acharam um contrato velho. Arquivo velho devia ficar velho.',
  a='Eu sei que tava. Sempre soube. Boa tarde.',
  b='Conheço muita gente com L. Lurdinha, Luzia, Leninha… Licença.')

# ---------------- A sala que ainda não existe (expansão) · H19 → H24 ----------------
m('expansao-01', 'Quero a sala dos fundos como sala de projetos. Me diz em três linhas se cabe.',
  a='Isso. Se virar quatro linhas, eu leio na sexta.',
  b='Você que me diz. Hoje cabe um servidor e um aquecedor.')
m('expansao-02', 'Medi a sala: 24 m², cabem 6 mesas. Mas tem 40 caixas lá dentro. Do Arnaldo.',
  a='Cadernos. Desde 1987. Uma etiqueta por ano.',
  b='Pra lugar nenhum. Ninguém tem coragem de perguntar pra ele.')
m('expansao-03', 'Reforma: R$ 42 mil, na conta do meio. Só se paga se a equipe crescer. Vai crescer?',
  a='Três cenários, por favor. Sem otimismo de comercial.',
  b='Ninguém. Por isso eu pergunto.')
m('expansao-04', 'Vamos crescer 50%! Eu sinto! Tenho três clientes quase fechados!',
  a='Metade?! …Tá. Metade de muito ainda é bastante.',
  b='Mandei. Um é "quando o filho dele casar". Talvez não conte.')
m('expansao-05', 'Oi, {jogador}! Tô aqui no hospital com meu pai, mas vi sua projeção da sala. Antes de tudo: você tá contando gente, mesa ou dinheiro?',
  a='Então começa pelos pedidos de vaga, não pela venda. É mais honesto.',
  b='Pode ser. Mostra também o cenário em que não se paga.')
m('expansao-06', 'Querem a sala. Aquelas caixas são minha vida em papel. Não quero jogar fora.',
  a='Como o site da kombi? Hm. Me mostra um caderno pronto antes.',
  b='No meu escritório não cabe. Em casa minha mulher não deixa.')
m('expansao-07', 'Digitalizei um caderno de teste, de 1987. Letra cursiva, conta de cabeça. E uma receita de bolo de fubá no meio!',
  a='Mostrei. Ele leu a receita em voz alta. Duas vezes.',
  b='Por ano e assunto. Tem uma pasta "pessoal" que eu nem abri.')
m('expansao-08', 'Li suas três linhas: cabem 6, custa 42 mil e se paga com 4 contratações. Faltou o risco.',
  a='Então começa como piloto, com 3 mesas e revisão em 6 meses. Assim eu assino.',
  b='Exato. Pensou como dono, não como comercial.')
m('expansao-09', 'Vão abrir a sala dos fundos, é? Limpo ela há anos. Sabia que tem uma janela atrás das caixas?',
  a='Dá pra árvore da rua. Bonita. Ninguém vê porque ninguém tira as caixas.',
  b='Da sala quieta, vou. Mas sala quieta guarda muita coisa. Às vezes demais.')
m('expansao-10', 'Sala aberta: 3 mesas, janela livre e caixas digitalizadas e guardadas. Cabe no depósito e na operação.',
  a='A Lúcia marcou. Disse "seis é seis".',
  b='A sua. Foi a sua conta que destravou.')

# ---------------- A dona Cida (cliente) · H25 → H28 ----------------
m('cliente-01', 'A nota de satisfação deu 4,6. Lindo. Mas a dona Cida cancelou. Cliente há 30 anos.',
  a='Olha. Uma nota bonita no geral pode esconder quem saiu batendo a porta.',
  b='Disse que "ninguém mais atende o telefone". Ela liga, não manda e-mail.')
m('cliente-02', 'Olhei as notas: 92% deram 5 e 8% deram 1. Ninguém deu 3. Ou ama, ou odeia.',
  a='Clientes antigos. Todos ligam. Todos esperaram mais de 10 minutos.',
  b='Telefone: 1,9. WhatsApp: 4,9. Achamos o problema.')
m('cliente-03', 'O sistema mede o WhatsApp. O telefone toca numa mesa vazia lá no canto.',
  a='Pela operadora, 140 no mês. Tudo cliente antigo.',
  b='A Lúcia, até ser promovida. Depois, ninguém. E ninguém percebeu.')
m('cliente-04', 'Eu atendia a dona Cida toda semana. Ela ligava pra pedir e pra conversar. Mais pra conversar.',
  a='Desde a kombi. Comprava do Arnaldo na rua. A primeira cliente, dizem.',
  b='Dá. Mas acho que quem tem que ligar é o Arnaldo.')
m('cliente-05', 'Uma cliente pequena saiu. Foco nos grandes! Oportunidade!',
  a='Quarenta? …Tá, ela não é pequena. É influencer de bairro.',
  b='Tô somando. Já passou de cliente grande. Desculpa, dona Cida.')
m('cliente-06', 'A dona Cida cancelou? Ela comprou minha primeira caixa em 1987. Na kombi. Me passa o telefone dela.',
  a='Vou ligar. E pedir desculpa. Coisa que não faço desde 1999.',
  b='Conta eu vejo depois. Primeiro eu ouço.')
m('cliente-07', 'O Arnaldo ligou e ela voltou! Pediu só uma coisa: "alguém que atenda e saiba meu nome".',
  a='Pus. Agora ligação tem dono e tempo de resposta.',
  b='A Camila topou. Disse que adora conversar. Isso a gente já sabia.')
m('cliente-08', 'Atendi a dona Cida! 22 minutos: 3 de pedido e 19 de novela. Mandou beijo pro Arnaldo.',
  a='Registrei. A novela fica entre nós. E tá ótima.',
  b='Hoje: 40 segundos. Ela disse que nem deu tempo de passar um café.')
m('cliente-09', 'A nota do telefone foi de 1,9 pra 4,4 em um mês. Virada de última hora!',
  a='Mandei. Dois canais, duas linhas, cada um no seu lugar.',
  b='Dois. Os dois por causa de preço. Aí já é outra conversa.')
m('cliente-10', 'A dona Cida mandou um bolo de fubá! Com bilhete: "Pra quem fez o telefone tocar de novo". É pra você.',
  a='Dividi. O Arnaldo pegou dois pedaços. Disse que é "controle de qualidade".',
  b='Guardei. Ela vai ligar pra agradecer. Mais 20 minutos de novela.')

# ---------------- O anexo que não devia circular (sigilo) · H13 → N06 ----------------
m('sigilo-01', 'Urgente: alguém mandou a planilha de salários pra lista "todos". Bloqueei. Falta saber quantos abriram.',
  a='Puxando. Se for ruim, vou precisar de um café e do RH.',
  b='Saiu da conta do Roberto. Ele jura que não foi ele.')
m('sigilo-02', 'Salário vazado dói na cabeça e no coração. Preciso de fatos, não de fofoca. Me ajuda?',
  a='Isso. O nome de quem abriu fica comigo. Mais ninguém.',
  b='Um aviso curto, sem culpar ninguém. Escreve comigo?')
m('sigilo-03', 'Não mandei salário pra ninguém! Nem sei onde fica essa planilha! Mal sei abrir planilha!',
  a='…Ficou. Fui buscar café. Uns 20 minutos. Café de reunião.',
  b='Tenho? Por que eu tenho? Eu não quero ter!')
m('sigilo-04', 'O registro mostra 7 aberturas. Envio às 12h03, do computador do Roberto, desbloqueado.',
  a='A câmera do corredor aponta pra parede. Clássico.',
  b='Doze pessoas. Deviam ser três. O problema começou bem antes do e-mail.')
m('sigilo-05', 'Tenho um palpite: ninguém mandou de propósito. O Roberto tem um atalho "enviar última planilha". Eu vi ele usar.',
  a='Testei com uma planilha_teste_gatinho. Foi pra todo mundo. Desculpa, gente.',
  b='Ele mesmo, em 2020, pra mandar vendas. Pegou a planilha errada aberta.')
m('sigilo-06', 'Tá, o atalho é meu. E a planilha do RH eu abri pra ver se meu aumento existia. Não existia.',
  a='Contei. Ela não gritou. Foi pior: ficou decepcionada.',
  b='Pedi uma vez em 2018, pra outra coisa. Ninguém tirou.')
m('sigilo-07', 'Achei uma folha impressa da planilha no lixo do 2º andar. Dobrei e guardei. Não li. Eu nunca leio.',
  a='Entreguei. Ela perguntou como eu sei o que é importante. Não respondi.',
  b='Papel dobrado em quatro é segredo. Em dois é rascunho. A vida ensina.')
m('sigilo-08', 'Acessos revisados: de 12 pessoas pra 3. O atalho do Roberto foi apagado. Ele chorou um pouco.',
  a='Na agenda. Acesso é igual chave: quem saiu, devolve.',
  b='Registrado. Metade era "pediu uma vez e ficou".')
m('sigilo-09', 'Conversei com as 7 pessoas que abriram. Ninguém espalhou. Obrigada por manter isso pequeno.',
  a='Era. Mas nem todo mundo faz o certo com fofoca na mão.',
  b='Uma coisa: me ajuda a escrever a regra em três linhas? O Eduardo só lê três.')
m('sigilo-10', 'Li a regra: acesso mínimo, revisão a cada seis meses, sem atalho de envio. Aprovado. E o Roberto ganha aumento quando vender.',
  a='Justo e fácil de conferir. Do jeito que você gosta.',
  b='Comunicado. Curto, sem nome. Ninguém precisa saber de quem era o atalho.')

# ---------------- A pasta do Arnaldo (memória) · H26 → H29 ----------------
m('memoria-01', 'Lembra da pasta NÃO ABRIR? Pode abrir. Quero que alguém de confiança veja. Você.',
  a='Isso. Ele cuida do computador. Você cuida do sentido.',
  b='Meus cadernos escaneados. De 1987 a 2009. A empresa antes de ter sistema.')
m('memoria-02', 'Pasta aberta. Os cadernos têm nomes tipo "caderno1", "caderno1 (2)" e "caderno1 final".',
  a='Pelo jeito, isso é de família nessa empresa.',
  b='Pela data da capa. A do arquivo é de quando escaneou, não serve.')
m('memoria-03', 'Ajudando com os cadernos: em 1990 as vendas eram de milhões! A empresa era rica?',
  a='Ah. Milhões de nada? Que decepção vintage.',
  b='Corrigi pela inflação. Os milhões viraram uns 8 mil reais por mês. Ainda era bom!')
m('memoria-04', 'Pra comparar 1990 com hoje: corrige a moeda, a inflação e o número de clientes. Senão vira poesia.',
  a='Cada passo com a fonte. Poesia eu leio em casa.',
  b='Por cliente. O total cresce só porque o tempo passa.')
m('memoria-05', 'Oi, {jogador}! Meu pai tá cochilando e aproveitei pra ver o que você montou de 1987 até hoje. O que mais te surpreendeu?',
  a='Também vi. As vendas caíram 70% num mês e voltaram em três. Pergunta pro Arnaldo.',
  b='Interessante. Fidelidade ou falta de opção? Vale perguntar.')
m('memoria-06', '1995. A enchente. Perdi o estoque todo. Uma moça que limpava o depósito salvou os cadernos. Sem eles, eu não sabia quem me devia.',
  a='Uma moça com os problemas dela. Fugia de alguma coisa. Nunca perguntei. Ela nunca contou.',
  b='Salvaram. Cobrei quem devia, paguei quem eu devia. Recomecei com papel molhado.')
m('memoria-07', 'No caderno de 1995 tem uma página só: "L. — devo minha empresa. Pagar enquanto viver". E um valor por mês.',
  a='Não comento. Mas tô arrepiada. Até o cabelo.',
  b='Bate com um pagamento mensal que a Tereza faz desde 2009. Tá, agora tô MUITO arrepiada.')
m('memoria-08', 'Soube que estão lendo os cadernos velhos. Caderno velho molha fácil. Cuidado com eles.',
  a='Eu sei. Eu cuidei antes. Quer dizer… todo mundo cuida de papel. Licença.',
  b='Conheço água. Água leva tudo que não tem alguém pra segurar. Boa tarde.')
m('memoria-09', 'Quero um arquivo digital com tudo: cadernos, vendas corrigidas e a página de 1995. Essa pode ficar fechada.',
  a='Só minha. E de quem eu disser, quando eu for embora.',
  b='Fica. Ela achou tudo, vai achar de novo. E é discreta, apesar da franja.')
m('memoria-10', 'Vi o trabalho dos cadernos pronto. 38 anos, uma enchente e uma empresa que voltou. Daqui do hospital, fiquei orgulhosa de você.',
  a='Teve. Mas foi você que fez as perguntas certas. Até pros cadernos.',
  b='Vamos. Pra lembrar que empresa cresce, cai e volta.')

# ---------------- O pacote (fechamento) · H33 → H35 ----------------
m('fechamento-01', 'Sexta, último dia antes das férias coletivas. Todo mundo quer resolver pendência às 17h59.',
  a='Isso. Pendência com dono e data. Sem dono, não existe.',
  b='O telefone da dona Cida e a sala dos fundos. O resto espera janeiro.')
m('fechamento-02', 'Checklist da recepção: duas bombonas cheias e uma reserva. Copiadora ok. E 12 cápsulas de chocolate escondidas. Achei!',
  a='Fechado. Primeira sexta em anos que não falta nada.',
  b='A Bia. Disse que é "pra quem merecer". Peguei uma. Mereci.')
m('fechamento-03', 'Backup de férias: servidor, pasta do Arnaldo, arquivo da Bianca. Tudo duplicado, do jeito bom.',
  a='Testei. Voltou tudo. Até o site da kombi, com a música.',
  b='Eu e mais uma pessoa. Você. Não perde, hein.')
m('fechamento-04', 'Água, luz, telhado e porta: tudo certo pras férias. Pela primeira vez sem eu ficar de plantão.',
  a='Vou viajar sem o notebook. Talvez.',
  b='O Omar passa na terça. E a Lourdes tem a chave. Sempre teve.')
m('fechamento-05', 'Vídeo de fim de ano, só pro grupo: 39 anos, 1 kombi e 4.112 visitas no site. Bombou aqui dentro.',
  a='Mandei. Ele respondeu com um áudio de 4 minutos. Ainda não tive coragem de ouvir.',
  b='Conferi com a Tereza. Ela disse "ok". É o meu Oscar.')
m('fechamento-06', 'Ano fechado. Água, luz, café e notas, tudo batido. Sobrou pro bônus. Pequeno, mas honesto.',
  a='É o único que eu assino.',
  b='O Eduardo, com critério escrito. Você ajudou a escrever, lembra?')
m('fechamento-07', 'Antes de ir: arquivo oficial em ordem, tudo com nome de gente. E um post-it fofo em cada pasta.',
  a='Sabia que você entendia. Até o Marcos sorriu. Eu vi.',
  b='Ninguém nunca tinha falado isso. Vou printar. E emoldurar.')
m('fechamento-08', 'Último dia do ano e a fila tá zerada! Nem acredito. E agora, o que vem?',
  a='Então vou descansar e volto com tudo. Valeu por tudo, sério.',
  b='Dormir em casa. Na minha cama. Não no sofá do saguão.')
m('fechamento-09', 'Antes das festas: você pôs ordem nos meus números sem tirar a alma deles. Até janeiro.',
  a='Ah: a reunião do dia 15 agora tem duas cadeiras ocupadas. Eu e você. Se quiser.',
  b='Confiança se ganha em caderno, um dia por vez. Você ganhou.')
# fechamento-10 fica igual: é curto de propósito.

# ---------------- De onde eu vim (passado, por biografia) ----------------
m('passado-0-1', '{jogador}, o sistema da loja travou de novo. Você vem no domingo?',
  a='Separo. E faço aquele bolo que você gosta.',
  b='Mandei. Não sei o que é print, mas mandei foto da tela.')
m('passado-0-2', 'Meu bem, sua tia quer saber se agora você "mexe com computador".',
  a='Ela disse que é a mesma coisa. Desisti de explicar.',
  b='Falei. Agora ela quer que você conserte a TV dela.')
m('passado-0-3', 'Um cliente perguntou se a loja tem "esse tal de dashboard". Tem?',
  a='Vou fazer um bolo maior, então.',
  b='Falei. Ele riu e comprou duas coisas.')
m('passado-0-4', 'Mostrei a foto do seu crachá pra vizinha. Ela perguntou se você é gerente.',
  a='Ainda. Gostei do ainda.',
  b='Falei. Ela disse que parece importante. É?')
m('passado-1-1', '{jogador}! Soube da mudança de área. A gente ainda faz aquele relatório na mão, acredita?',
  a='Pois é. Se quiser um bico pra automatizar, me chama.',
  b='Uma tarde? A gente gasta uma semana por mês nisso.')
m('passado-1-2', 'Contei pro pessoal da sua mudança. Disseram que foi coragem mudar a essa altura.',
  a='Melhor medo do mundo. Sucesso aí!',
  b='Falei. Teve gente que ficou com inveja.')
m('passado-1-3', 'Fiz aquela fórmula que você comentou. Quebrou tudo.',
  a='Mandei. Não conta pra ninguém.',
  b='Numa cópia. Nunca tinha pensado nisso.')
m('passado-1-4', 'Abriu uma vaga aqui na sua antiga área. Pensei em indicar alguém. Você conhece?',
  a='Fechado. Se mandar bem como você, já tá contratado.',
  b='Boa. Vou roubar essa ideia.')
m('passado-2-1', 'Socorro. O cliente da impressora voltou. Ele disse que você "entendia ele".',
  a='Clássico. Funcionou. Você é lenda.',
  b='Falei. Ele mandou um abraço e outra impressora.')
m('passado-2-2', 'Tô estudando SQL por sua causa. Por onde eu começo?',
  a='Anotado. Parece feitiço.',
  b='Profundo. Vou fingir que entendi.')
m('passado-2-3', 'Esqueci a senha do sistema novo. Lembrei de você por reflexo.',
  a='…Funcionou. Não comenta com ninguém.',
  b='Pago um café. Dois.')
m('passado-2-4', 'Rodei minha primeira consulta! Voltou 0 linhas.',
  a='Era o WHERE. Tô me sentindo um hacker.',
  b='Bonito isso. Mas era o WHERE mesmo.')
m('passado-3-1', 'E aí! O inventário deu diferença de novo. Lembrei de você.',
  a='Contamos. Tava lá. Você ainda manda aqui.',
  b='Lançaram! Duas linhas, uma caixa. Como você sabia?')
m('passado-3-2', 'O chefe perguntou se você volta.',
  a='Vem. O café continua ruim.',
  b=('Fala que agora eu confiro tudo duas vezes.', 'Falei. Ele riu. Mas anotou.'))
m('passado-3-3', 'Trocaram o sistema do estoque. Agora tem relatório. Ninguém sabe ler.',
  a='Achei. Tava negativo. Isso pode?',
  b='Mandei. Você explica melhor que o treinamento.')
m('passado-3-4', 'Churrasco do pessoal no sábado. Você vem?',
  a='Fechado. Traz a planilha também. Brincadeira!',
  b='Mando. Vai ter foto da prateleira 4 também.')
m('passado-4-1', '{jogador}, topa contar pra minha turma como foi sua primeira entrega?',
  a='Melhor ainda. Eles precisam ver como é de verdade.',
  b='Normal. Vai assim mesmo, vai ser ótimo.')
m('passado-4-2', 'A turma amou! Um aluno quer te mandar currículo.',
  a='Mandou. Já tá suando frio.',
  b='Anotei. Virou a frase da aula.')
m('passado-4-3', 'Um aluno perguntou se precisa ser bom em matemática pra trabalhar com dados.',
  a='Anotei. Ele ficou mais tranquilo.',
  b='Gostei. Virou pergunta de prova.')
m('passado-4-4', 'Querem você na semana acadêmica. Vinte minutos, sem pressão.',
  a='Perfeito. É o que eles mais precisam ouvir.',
  b='Marquei às 19h. Tem pão de queijo.')
m('passado-5-1', 'Um aluno perguntou se estatística serve "na vida real". Lembrei de você.',
  a='Vou usar isso na aula. Com crédito.',
  b='Ele riu. Acho que entendeu tudo.')
m('passado-5-2', 'E aí, ainda pensa em mestrado?',
  a='Também é um bom mestrado.',
  b='Então já tem tema. Me procura.')
m('passado-5-3', 'Vi um gráfico no jornal com o eixo começando em 90. Lembrei de você.',
  a='Usei na aula. Você virou exemplo de novo.',
  b='Mandei. Acharam em dois minutos. Orgulho.')
m('passado-5-4', 'Topa escrever um artigo comigo sobre dado de empresa real?',
  a='Claro. Sem nome de ninguém. Te mando o rascunho.',
  b='Simples é o mais difícil. Combinado.')
m('passado-6-1', 'Fechamento hoje. Lembrei de você às 23h, na planilha de 40 abas.',
  a='41. Criaram mais uma.',
  b='Sério? Te devo um almoço. Vários.')
m('passado-6-2', 'Usei seu script! Terminei às 18h. Chorei um pouco.',
  a='Vale. Contei pra todo mundo que foi você.',
  b='Conferi. Bateu. Você estragou minha desculpa pra hora extra.')
m('passado-6-3', 'A auditoria elogiou o fechamento. Não contei que foi seu script.',
  a='Vou contar só pro chefe. Quando ele estiver de bom humor.',
  b='Documentei. Primeira vez na história do setor.')
m('passado-6-4', 'Aquele almoço que te devo. Sexta?',
  a='Pago. Vale cada centavo.',
  b='Impossível. Mas vou tentar.')
m('passado-7-1', 'Viu nossa campanha nova? Recorde de curtida!',
  a='…Ainda não olhamos. Você mudou mesmo.',
  b='Fim de semana. Por quê? Ai, já sei o que você vai dizer.')
m('passado-7-2', 'Meu chefe quer te chamar de volta pra "deixar os números bonitos".',
  a='Vou usar isso na reunião. Sem citar a fonte.',
  b='Disse. Ele pediu pra eu aprender SQL.')
m('passado-7-3', 'Fizemos teste A/B! O B ganhou com 3 pessoas a mais.',
  a='…Quarenta. Já sei, já sei.',
  b='Vou rodar. Meu chefe odiou, mas vou.')
m('passado-7-4', 'Mostrei um relatório só com venda, sem curtida. Silêncio na sala.',
  a='Bom. Depois todo mundo pediu cópia.',
  b='Aqui é assustador. Mas tô gostando.')


def _js():
    curto = {}
    for id, d in N.items():
        o = {'t': d['t']}
        for k in ('a', 'b', 'c'):
            if k in d:
                v = d[k]
                o[k] = {'x': v[0], 'r': v[1]} if isinstance(v, tuple) else {'r': v}
        for k in ('la', 'lb'):
            if k in d:
                o[k] = d[k]
        curto[id] = o
    dados = json.dumps(curto, ensure_ascii=False, separators=(',', ':'))
    return ("/* [18/12 David] textos novos do HookZap: tom caloroso, sem trocadilho de dados */\n"
            "(()=>{const N=" + dados + ";for(const a of zapCatalog.arcs)for(const e of a.events){const n=N[e.id];if(!n)continue;e.text=n.t;"
            "for(const c of e.choices){const m=n[c.id];if(!m)continue;if(m.x)c.text=m.x;if(m.r)c.response=m.r;const l=n['l'+c.id];if(l&&c.relay)c.relay.text=l;}}})();\n")


ANCORA = "/* Offline story state machine. Uses game minutes, never wall-clock deadlines. */"


def aplicar(h):
    return hcmod.trocar(h, ANCORA, _js() + ANCORA, 'HookZap textos novos')
