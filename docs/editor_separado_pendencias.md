# Editor separado: lista completa e o que ficou pronto (pacote da noite de 27 para 28/11/2026)

O David pediu para partir do editor antigo, copiar tudo sem retirar nada, somar as ferramentas do editor novo, melhorar o visual e terminar até a manhã de 28/11. Ele autorizou qualquer melhoria sem esperar OK.

**Publicado:** versão 7 no mesmo link, https://claude.ai/artifact/8UDiS6TqtfZCLB7YntXadK, às 03h40 de 28/11. O cenário que já estava salvo no banco da página continua lá.

Situação: ✅ feito e testado · ⚠️ feito em parte (a nota explica) · ⬜ não feito

## Como usar (resumo)
- **Embaixo** ficam as três abas: 🪑 **Cenário**, 🧑‍💼 **Equipe** e 🌱 **Vida**.
- **Cenário, coluna da direita:** é o painel completo do editor antigo, com duas abas.
  - **🧱 Objeto:**
    - Encontrar no cenário e Objeto selecionado;
    - **📐 Posição X·Y·Z** (nova);
    - Girar e espelhar, Tamanho e altura, Duplicar e organizar, Ajustes avançados (inclinação);
    - **🔊 Som**, **💡 Luz** e **🔁 Movimento** (novos).
  - **⚙️ Cenário e câmera:**
    - Selecionar ou Mover a vista, as câmeras e a câmera livre;
    - Encaixes e proteção, Objetos ocultos;
    - Arquivos (Exportar/Importar JSON), Recuperar uma versão;
    - Como editar, Ajuda e créditos, Atalhos.
- **Todo número** tem campo para digitar, com − e + dos lados. Segurando o botão, o número continua mudando. A mudança entra sozinha ao soltar o botão ou apertar Enter.
- **Cada seção** abre e fecha pelo título e lembra como você deixou.
- **Equipe, na direita:**
  - em cima: pessoa, animação e "Na mão" (com "＋ outro", que abre uma janela com todos os objetos, miniaturas, busca e ⭐ atalhos);
  - embaixo: o painel antigo da equipe, com X, Y, Z, direção, Aplicar posição, Localizar, Restaurar, ponto de conversa e **todas as rotas**;
  - **🖱️ Mouse da mesa**, para ligar ou desligar o movimento.
- **Vida:**
  - pinos no mapa: arrasta para mudar o lugar e puxa a seta dourada para girar;
  - "Para onde vai", com bolinhas;
  - rotina em passos na barra de baixo, com som e efeito por lugar;
  - botões ▶ **Testar só um** e 👥 **Com todos**.
- **✨ Claude** (no topo): tira dúvidas e faz mudanças, como "gira a impressora 90 graus" ou "põe a planta em X 3,5 e Z 2". Ctrl+Z desfaz.
- **💾 Salvar** guarda no banco da página o cenário, a equipe, a vida, o som, a luz, o movimento, os mouses e os .glb.

## A. Regra de base
| # | O que | Situação |
|---|---|---|
| A1 | Todas as ferramentas do editor antigo continuam. | ✅ O painel antigo está encaixado com os mesmos botões e eventos. As ferramentas que a "camada hcx" espalhava pela tela (barra de cima, coluna da esquerda, rodapé) voltaram para dentro do painel. |
| A2 | Visual novo, seções que abrem e fecham e lembram como ficaram, mais espaço para o escritório. | ✅ |

## B. Pedidos do David (prints de 27/11)
| # | O que | Situação |
|---|---|---|
| B1 | Categorias numa lista suspensa. | ✅ Com contagem e o grupo novo "🧩 Pequenos". |
| B2 | Barra de cima cortando o ✨ Claude. | ✅ Barra compacta em tela menor. |
| B3 | Tirar a caixa "Peça… centro X…" de cima do objeto. | ✅ |
| B4 | Tirar o texto vermelho do "Objeto travado". | ✅ O cartão antigo com esse texto saiu; o painel antigo mostra só "Objeto · bloqueado". |
| B5 | Campo para digitar com setas no lugar das barrinhas. | ✅ Em todo número: medidas, Y, giro, inclinação, X/Y/Z do NPC e pontos de rota. |
| B6 | "Livro" pondo uma estante na mão. | ✅ |
| B7 | Escolher qualquer objeto para a mão. | ✅ Na Equipe e na Vida. |
| B8 | Editar a posição do NPC (X, Y, Z, direção…). | ✅ Pelo painel antigo, com − e +. |
| B9 | Rotas da equipe completas. | ✅ Pontos, repetir, lista, X/Z, animação, espera, giro final, aplicar, antecipar, adiar, excluir, testar, parar. |
| B10 | Pôr e tirar movimento de objeto (mouse da Helena e do Marcos). | ✅ Para os mouses: a chave 🖱️ funciona no editor na hora. ⚠️ Para os outros objetos, o tipo de movimento (balançar, girar, piscar, subir e descer) fica gravado, mas só se mexe no jogo depois que o Claude programar isso numa build nova. |

## C. Ferramentas novas
| # | O que | Situação |
|---|---|---|
| C1 | Mover nos 3 eixos X, Y, Z. | ✅ "📐 Posição X·Y·Z". Respeita paredes; Ctrl+Z desfaz. |
| C2 | Girar e inclinar. | ✅ Giro horizontal ±1° e ±45/90°, mais a inclinação X e Z do antigo. |
| C3 | Som nos objetos. | ⚠️ No editor: escolher som, volume, "quando usam" ou "sem parar", distância, ▶ ouvir e enviar mp3/wav próprios. Tocar no jogo precisa de build nova. |
| C4 | Iluminação nos objetos. | ⚠️ No editor: ligar, cor, força, alcance e altura, com prévia em brilho. A luz de verdade no jogo precisa de build nova. |
| C5 | Componentes pequenos (lata, papel, copo…). | ✅ Grupo "🧩 Pequenos" no catálogo (207 itens). |
| C6 | Aba Vida. | ✅ Testado: a pessoa levanta, acha o caminho e anda. No navegador de teste (sem placa de vídeo) anda devagar; no Chrome normal anda na velocidade certa. |
| C7 | Efeitos (folha da xerox, lata da máquina). | ⚠️ Escolhidos por lugar na aba Vida e gravados. Aparecem no jogo depois da build nova. |
| C8 | "Juntar em um só". | ✅ Versão 12 (29/11): **🧩 Juntar em uma peça só**, no cartão "Duplicar e organizar". Veja a seção H. |
| C9 | Abrir pasta de .glb. | ✅ Testado com a caneca, a estante metálica e o kit de escritório da pasta `objetos_para_incluir`. Entram em "📁 Importados" com miniatura e cor. Modelo em escala estranha (a caneca veio com 2,4 m) se acerta em Tamanho. |
| C10 | Chave "Sala de hoje / Sala do sênior". | ✅ "Hoje" esconde os 20 móveis do sênior, como o jogador vê. Isso não apaga nada do cenário salvo. |
| C11 | ✨ Claude dentro do editor. | ⚠️ Pronto, mas só funciona no link do claude.ai. Não deu para testar on-line porque o navegador de teste pede login. Confira de manhã. |
| C12 | Salvar tudo e baixar .json. | ⚠️ O banco guarda tudo. O ⬇ .json baixa só o cenário (o layout), como antes. |

## D. Para fechar
| # | O que | Situação |
|---|---|---|
| D1 | Testar no navegador de teste. | ✅ As três abas, todos os cartões, setas, X/Y/Z, luz, janela de objetos, Vida, .glb, sala do sênior e Claude abrindo. Nenhum erro no console. |
| D2 | Publicar no mesmo link. | ✅ Versão 7. Só subiram os 5 arquivos que mudaram; os modelos dos NPCs são os mesmos. A página agora tem permissão para guardar arquivos (sons e .glb) e para usar o Claude. |
| D3 | Escrever o que ficou pronto. | ✅ Este arquivo. |
| D4 | Levar para o jogo o que o editor grava (rotinas, sons, luzes, movimentos, efeitos, .glb). | ⬜ Precisa de uma build nova do jogo, com número de versão. O Claude pergunta antes. |

## Para conferir de manhã (David)
1. Abra o link e veja se o cenário salvo aparece.
2. Teste o ✨ Claude ("gira a impressora 90 graus"). Na primeira vez, o navegador pode pedir permissão.
3. Envie um som seu (mp3) num objeto e clique em 💾 Salvar.
4. Se algo estiver estranho, mande print. Vou anotando aqui para o próximo pacote.

## E. Teste do David em 28/11 (pacote seguinte)
| # | O que o David viu | Situação |
|---|---|---|
| E1 | A barrinha que flutua em cima do objeto (girar, duplicar, travar, apagar) continuava lá. | ✅ Versão 8: saiu. As mesmas ações continuam no painel da direita e nas teclas (Delete apaga, Ctrl+Z desfaz). |
| E2 | O som da máquina não tocava. | ✅ Versão 8. Causa: o tocador do jogo só funciona depois que o jogador "entra" no jogo, o que nunca acontece no editor. O editor agora tem tocador próprio. |
| E3 | Não conseguia enviar o próprio áudio. | ✅ Versão 8. Causa: o armazenamento de arquivos da página não aceita áudio. Agora o mp3/wav vira um wav leve (mono, até 30 s) e fica no banco da página, em partes. ⚠️ Testado só fora do claude.ai: conferir no link. |
| E4 | Editar os sons pré-programados. | ✅ Versão 8: **🎚️ Estúdio de som**. Onda com corte arrastável no começo e no fim, volume, tom e velocidade, entrada e saída suaves, abafar, graves, agudos, eco, tempo do eco, repetir e tocar ao contrário. Inclui ▶ ouvir, ↺ voltar ao original, ＋ salvar como versão nova, ⬇ baixar .wav e ✓ usar neste objeto. Mudar um som do jogo vale para todos os objetos que o usam; a versão nova vale só onde for escolhida. |
| E5 | Luz: não dá para editar direito; precisa ser lapidada. | ✅ Versão 9: **💡 Estúdio de luz**. Abre pelo cartão "Luz do objeto". O círculo de brilho antigo saiu: a luz agora é desenhada de verdade e clareia e tinge chão, paredes, móveis e pessoas em volta. |
| E6 | Luz em só uma parte do objeto (vidro do micro-ondas, tela da TV e do computador, LED da impressora, máquina de venda), com tipo de LED, cor e formato. | ✅ Versão 9. 🎯 Clicar na parte do objeto. Escolher como pegar a parte: só a face, a região parecida (com "Tamanho da região"), toda a cor parecida, o objeto inteiro ou nenhuma (só luz). Tipos: Tela, Vidro aceso, LED, Fita de LED, Lâmpada, Livre. Também: 9 cores prontas mais qualquer cor, brilho da parte, luz no ambiente (ponto, para baixo, faixa), força, alcance, distância da peça e X/Y/Z. Efeitos: fixa, pisca devagar, pisca rápido, respirando, mau contato. Várias luzes por objeto, duplicar, desligar e 🌙 Ver no escuro. ⚠️ Até 16 luzes com alcance acesas por andar ao mesmo tempo. Objetos com imagem (textura) na tela não mudam de cor na parte, só na luz em volta. |
| E7 | Salvar o objeto editado (ex.: impressora com som e LEDs) num arquivo para baixar e abrir depois, já pré-salvo. | ✅ Versão 9: cartão **⭐ Objeto pronto**. Guarda medidas, giro, inclinação, espelho, altura, som (com os ajustes do estúdio; se for som seu, o áudio vai junto), luzes e movimento. Opções: ⭐ Guardar nos meus objetos prontos (fica no catálogo, em "⭐ Meus objetos prontos", e é só arrastar), ⬇ Baixar .hcobjeto (arquivo para guardar no computador) e ⬆ Abrir .hcobjeto. O ✕ no catálogo tira um objeto pronto da lista. ⚠️ Baixar e o banco só funcionam no link do claude.ai. |

Fonte: elaborado pelo autor (2026).

## F. Versão 10 (27/11): vistas por cargo
| # | O que | Situação |
|---|---|---|
| F1 | Chave Hoje / Pleno / Sênior no alto (antes: Sala de hoje / Sala do sênior). | ✅ Testada no navegador de teste. Sênior mostra a sala do sênior; Hoje e Pleno escondem. |
| F2 | Cartão "🏷️ Em que cargo aparece" no objeto: Sempre, Só júnior, Do pleno em diante, Só sênior. | ✅ Testado com uma mesa: some na vista Pleno, volta em Hoje. O ⬇ .json e o 💾 Salvar levam a marca. |

## G. Versão 11 (28/11): formas de luz
| # | O que | Situação |
|---|---|---|
| G1 | Desenhar a luz numa forma (retângulo, arredondado, círculo, linha) colada no objeto, como a tela do computador. | ✅ Estúdio de luz → 2 · Onde acende → ✏️ Desenhar forma → 🎯 clicar no objeto. Largura, altura, girar, mover ↔ ↕ e afastar da superfície. A forma acompanha o objeto. |
| G2 | Copiar, duplicar, repetir e salvar formas. | ✅ ⧉ Duplicar (cópia ao lado), 🔁 Repetir em fileira (quantas, direção, espaço), ⭐ Minhas formas de luz (guardar com nome e usar em outro objeto). Vão junto no ⭐ Objeto pronto. |
| G3 | Testado no navegador de teste. | ✅ Forma desenhada na cena, troca para círculo, fileira de 4 e "LED verde" guardada. ⚠️ No jogo, entra junto com as outras luzes numa build futura. |

## H. Versão 12 (29/11): juntar em uma peça só
| # | O que | Situação |
|---|---|---|
| H1 | **🧩 Juntar em uma peça só** (cartão "Duplicar e organizar"). Selecione um grupo, ou várias peças com "Selecionar vários", e clique. | ✅ As peças viram um objeto só, no mesmo lugar ao milímetro. Ele leva o nome da maior peça, para a aba Vida continuar reconhecendo xerox, bebedouro e outros. As peças de antes ficam excluídas, não apagadas. |
| H2 | Tirar as faces escondidas. | ✅ Sai cada face que fica dentro de outra peça ou encostada nela. O teste é por dentro da malha, com 3 raios, e não pela caixa em volta. Assim nada visível some. Teste com 4 fichários empilhados: saíram 13 faces de 1.048. |
| H3 | Voltar atrás. | ✅ **↩ Desfazer junção** volta todas as peças de uma vez. O Ctrl+Z também funciona, um passo por vez. |
| H4 | Não perder ao reabrir. | ✅ O objeto novo é guardado como um .glb no arquivo da página, igual aos .glb importados. Ele fica em "📁 Importados" e volta antes do cenário salvo abrir. Clique em 💾 Salvar depois de juntar. ⚠️ Testado fora do claude.ai, onde o arquivo da página não existe. Conferir no link. |
| H5 | Regras. | Paredes, portas, peças com "Bloquear objeto" e mesas ou sofás usados pelos personagens não entram na junção. O som, a luz e o movimento que estavam nas peças de antes não passam para a peça nova: é preciso pôr de novo. |
| H6 | No jogo. | ⬜ Como os outros .glb, a peça juntada só aparece no jogo depois da build nova (D4). |

Fonte do código: `11_codigo_fonte/editor_separado/editor_juntar.js`, já incluído em `atualizar_ui.py` e em `montar_editor.py`.

## I. Versão 13 (30/11): mouses e livro embutidos
| # | O que | Situação |
|---|---|---|
| I1 | Mouse da Helena e do Marcos, que vinha "embutido" no personagem, em posição errada e sem como mover. | ✅ Saiu, no motor. No lugar, o David arrasta um **mouse_computador** do catálogo para a mesa e ajusta em 📐 Posição X·Y·Z e Girar. O cartão "🖱️ Mouse da mesa", na Equipe, explica isso. O mouse do Sérgio continua, porque não foi pedido. |
| I2 | Livro verde do Sérgio, da rotina antiga de buscar o livro (desligada desde a 1.1.0), parado na estante do almoxarifado. | ✅ Saiu, no motor. Se quiser um livro ali, use um do catálogo. |
| I3 | No jogo. | ⬜ Entra na build 1.4.0: aplicar `embutidos_motor.patch_motor(h)` na montagem do jogo. O `montar_editor.py` já aplica no editor. Para voltar a mostrar: `root.hcMouseEmbutido = true` / `root.hcLivroEmbutido = true`. |
| I4 | Falta do David. | Pôr os mouses novos nas mesas da Helena e do Marcos e clicar em 💾 Salvar. |

## J. Versão 14 (30/11): fechamento do editor (David autorizou terminar tudo e avaliar depois)
| # | O que | Situação |
|---|---|---|
| J1 | Caber na tela com o zoom do Chrome em 100%. | ✅ Testado em 1366×768, 1366×657 (notebook, descontando a barra do Chrome) e 1600×900: Cenário, Equipe, Vida e os estúdios de luz e de som cabem sem corte. Na Vida, o botão "📍 Novo lugar" ficava atrás da coluna da esquerda e foi para a direita. |
| J2 | **Cópia completa.** | ✅ O **⬇ .json** baixa tudo: cenário, equipe, vida, objetos (som, luz, movimento, .glb, juntados, mouses) e os sons enviados por você. O botão novo **⬆** abre uma cópia completa (grava tudo no banco da página e recarrega) ou uma cópia só do cenário (formato antigo). Testado com banco simulado: tudo volta igual. |
| J3 | Revisão geral. | ✅ Volta completa pelas três abas, os dois andares, as vistas por cargo, a seleção, o giro, o desfazer, o estúdio de luz, o estúdio de som, a Equipe com animações, a Vida e o ✨ Claude. Nenhum erro na página. |
| J4 | Celular. | Não entra: o jogo e os editores são só para computador (regra do projeto). |

**Fica com o David:**
- Pôr os mouses novos nas mesas da Helena e do Marcos.
- Pôr a mesa em L do pleno.
- Placas de banheiro, quando quiser.
- Conferir no link: ✨ Claude, envio de áudio próprio, peça juntada depois de salvar e a cópia completa (⬇ e ⬆).

**Fica para a build 1.4.0:** levar ao jogo o que o editor grava (D4) e os embutidos (I3).

## K. Versão 15 (30/11): pedidos do David
| # | O que | Situação |
|---|---|---|
| K1 | Desenhar a luz arrastando de um canto ao outro (tela da máquina de lanches, do computador, da TV). | ✅ Estúdio de luz → ✏️ Desenhar forma → 🎯 → clique num canto da tela e arraste até o canto oposto. A forma fica do tamanho exato, colada na face, e o tamanho aparece enquanto arrasta. Um clique sem arrastar funciona como antes. |
| K2 | Giro nos três eixos. | ✅ Cartão **🔄 Giro X · Y · Z**, abaixo da posição. X inclina para frente e para trás; Y é o giro no chão; Z inclina para os lados. Tem número, − e + (passo de 1°), e o Ctrl+Z desfaz. A inclinação respeita paredes: se o objeto encostar em algo, ela não entra. |
| K3 | "Bloquear objeto" não aparecia. | ✅ A caixinha voltou ao cartão "Objeto selecionado", com "Esconder objeto na edição" e "Excluir objeto". A camada do painel antigo escondia as três desde que a barrinha flutuante saiu, na versão 8. |
| K4 | Fonte do painel 1 ou 2 pontos menor. | ✅ Painel da direita (Cenário, Equipe e Vida) com cerca de 13 px em vez de 14 px. |
| K5 | Seleção por área de vários objetos. | Descartado: o David esclareceu que queria o K1. |

## L. Versão 16 (30/11): a luz segue o ponteiro em qualquer câmera
| # | O que | Situação |
|---|---|---|
| L1 | Na câmera livre, a forma ficava presa no canto do clique; numa isométrica, saía deslocada. | ✅ Duas causas. (1) A conta do arraste era só para as câmeras sem perspectiva. (2) Na câmera livre, o editor entregava as direções da câmera de cima. Agora o ponteiro "toca" o plano da face onde o arraste começou, em qualquer câmera (as 4 isométricas, a vista de cima e a livre). Testado: o canto inicial cai no clique e o final cai onde o mouse solta, com 1 px de diferença no máximo. |
| L2 | "Não consigo girar a luz". | Testado: o "Girar" do estúdio de luz gira a forma em volta do próprio centro, sobre a face (30° e 60°). Aguardando o David dizer se queria outro tipo de giro, como inclinar a luz para fora da face. |
| L3 | Quantas luzes por objeto? | Sem limite por objeto. No jogo, até 16 luzes **com alcance** (as que clareiam em volta) ficam acesas ao mesmo tempo em cada andar. As partes que só acendem (tela, vidro, LED sem luz em volta) não entram nessa conta. |

| L4 | Versão visível no topo, igual à do editor de animação. | ✅ Versão 17: selo verde **versão 17** ao lado de "Editor". O número acompanha cada publicação. |

## M. Versão 18 (30/11): forma da luz
| # | O que | Situação |
|---|---|---|
| M1 | A forma ficava torta e para fora na máquina de lanches. | ✅ A frente da máquina não tem vidro no modelo, e o clique pegava um pacote inclinado lá dentro. Agora a forma desenhada **gruda na face de fora**, endireitada: frente, lado, topo ou diagonal de 45°. |
| M2 | Mover a forma, e não só a luz. | ✅ Parte 2 do estúdio: **"Mover a forma (X · Y · Z)"**, com o brilho em volta indo junto. Com uma forma desenhada, a parte 4 não tem mais o mover só da luz, para não confundir. |
| M3 | Clicar na forma e arrastar com o mouse. | ✅ Com o estúdio aberto, clique na forma no escritório e arraste. Ela anda pela face, sem mexer no objeto nem na câmera. |
| M4 | Testes. | ✅ Os cantos caem no ponteiro, o arraste move a forma na mesma medida do mouse e X = 0,10 move exatamente 10 cm. As formas antigas não mudam: o encaixe na face vale para as desenhadas a partir da v18. |

## N. Versão 19 (30/11): parte A do estudo de iluminação (V-Ray)
| # | O que | Situação |
|---|---|---|
| N1 | Cor pela temperatura. | ✅ Régua **Temperatura da luz (Kelvin)**, de 2.000 a 8.000 K, e botões Abajur 2.700 · Quente 3.000 · Escritório 4.000 · Dia 5.000 · Tela 6.500. A cor livre continua: escolher uma cor desliga o Kelvin. |
| N2 | Luminárias prontas com valores realistas. | ✅ 9 opções: 💡 Painel do teto (4.000 K, para baixo, alcance 3,2 m) · 🔦 Spot embutido (3.000 K) · 🛋️ Abajur/de mesa (2.700 K, curto) · 🧱 Arandela (3.000 K) · 📺 Tela/TV/monitor (7.000 K, brilho 60%, clareia só 60 cm à frente) · 🪟 Vidro aceso (5.000 K) · 🔴 LED de aparelho · 〰️ Fita de LED (4.000 K) · ✨ Livre. |
| N3 | Guia. | ✅ "📐 Como montar a luz do ambiente", no topo do estúdio: teto → mesas → telas e LEDs, conferir no 🌙 em ~15%, e o contador "N de 16 luzes com alcance neste andar". |
| N4 | Parte B (motor: luz que não atravessa parede pelas costas, spot de verdade, arquivo .IES, exposição). | ⬜ Aguardando o OK do David. Entraria na 1.4.0. Estudo em `01_documentacao/estudo_iluminacao_vray.md`. |

## O. Versão 20 (01/12/2026): textura dos .glb importados
- **Problema:** os modelos feitos por IA (Tripo), como `Aparador_marrom.glb` da pasta `objetos_para_incluir/Feito_pelo_David`, apareciam como um bloco bege liso. O editor usava só a cor média da textura, e as portas, puxadores e prateleiras existem apenas na imagem.
- **Correção (`editor_painel.js`, `lerGlb`):**
  - Cada vértice pega a cor da textura (`TEXCOORD_0` + baseColor), lida em 256×256 com filtro bilinear.
  - Triângulos grandes na textura são divididos em 4, para o desenho não sumir. Um modelo de cerca de 16 mil triângulos vira cerca de 30 mil.
  - Sombreado assado na cor: topo claro, frente média, lados mais escuros.
  - Lê também `COLOR_0`, a cor por vértice.
- **Juntar (`editor_juntar.js`, `fazGlb`):** grava uma malha com `COLOR_0`, e não mais uma parte por cor. As peças juntadas ("Hook & Commit" no gerador) não recebem o sombreado de novo.
- Os .glb já salvos no banco são relidos ao abrir, então ficam corrigidos sozinhos.
- **Testado:**
  - Os 5 modelos da pasta abrem com textura e sem erro.
  - O Juntar grava e relê as cores sem diferença.
  - A vista do escritório **não** foi conferida, porque o Chrome de teste não desenhou a cena.
- **Build do jogo:** o motor também precisa ler os .glb assim. Entra junto com o item 2.7 da lista da 1.4.0.

## P. Versão 21 (01/12/2026): sala de hoje × sala do sênior
- **Problema:** o David montou a sala na vista "Hoje", e os objetos apareceram por cima dos móveis do sênior. A chave Hoje · Pleno · Sênior só muda a vista, objetos novos ficam como "Sempre" e o editor sempre abria no Sênior.
- **Correção:**
  - Nova opção de cargo **"Até o pleno (some quando vira sênior)"**, `p.cargo='ate_pleno'`. Ela está no motor (`v140/cargo_motor.py`: `cargoVisivel` e a lista do import) e no editor.
  - O cartão 🏷️ "Em que cargo aparece" vale para **a seleção inteira**: grupo, Shift ou quadro arrastado.
  - Objeto novo posto na vista Hoje ou Pleno sem cargo marcado: o editor avisa uma vez.
  - O editor abre na **última vista usada** (`localStorage hce-vista-cargo`).
- **Testado:** 3 peças marcadas de uma vez aparecem no Hoje e no Pleno e somem no Sênior; o cargo vai no exportLayout; a vista volta igual ao recarregar.
- **Build 1.4.0:** o `cargo_motor.py` já tem o `ate_pleno`, então entra junto.

## Q. Versão 22 (01/12/2026): o ratinho do depósito (parte 1 de 3)
- **Modelo:** "Field Mouse", de Mewn (Sketchfab), licença **CC-BY 4.0**. **O nome do autor precisa entrar nos créditos do jogo.**
  - Fica em `03_modelos_3d_e_animacoes/03_objetos_3_d/objetos_para_incluir/rato_Mewn_CC-BY/`, com `LEIA_ME_credito.txt`.
  - `rato.glb` é a versão leve: 1.800 triângulos (6.700 depois da textura), 19 cm com o rabo, focinho para +Z.
  - `original_field_mouse_animado.glb` tem o esqueleto e a animação de 6 s, para a parte 2.
  - Script de Blender: `scratchpad/rato_blender.py`. As posições do glTF com esqueleto já estão no espaço da cena.
- **Motor (`bichos_motor.py`, entra no `montar_editor.py`):** `hcAndarDesenha(p)` dentro do `drawCopies`. A peça com `mov.tipo='andar'` passeia dentro de um raio em volta de onde foi posta: anda, vira, para e "cheira".
  - Não tem colisão.
  - No editor, a peça selecionada fica parada.
  - O editor preenche `globalThis.__hcAndantes`.
- **Editor:** movimento "🐭 Andar pela sala (bichinho)", com raio de 5 a 400 cm (padrão 80), velocidade e "↻ Virar o focinho 90°".
- **Testado:** o ratinho sai do lugar e vira. A vista do escritório não foi conferida, porque o Chrome de teste não desenha a cena.
- **Falta:**
  - Parte 2: patas e rabo mexendo (assar a animação em quadros).
  - Parte 3: o jogo, na 1.4.0, preencher `__hcAndantes` a partir do banco e ler .glb (item 2.7).

## R. Versão 23 (01/12/2026): ratinho animado (parte 2 de 3)
- **A animação do arquivo não é de andar:** são 6 s do ratinho parado, cheirando, olhando em volta e se erguendo.
  - O ratinho toca essa animação quando para.
  - Ao andar, a animação se desfaz em 0,25 s e ele anda com o passinho.
- **O Blender deforma mal esse esqueleto** (Sketchfab/FBX). Por isso a animação é calculada à mão pela regra do glTF, em `11_codigo_fonte/ferramentas_animacao/rato/`:
  - `rato_skin.py` gera os quadros a 12 por segundo;
  - `rato_reduz.py` reduz a malha crua no Blender;
  - `rato_glb.py` monta o .glb com `meshes[0].extras.hcQuadros = {n, fps, bufferView, verts}`.
- **Correção de tamanho:** a versão da v22 tinha saído fina demais (malha da importação do Blender). Agora são 4,8 × 6,1 × 18,4 cm.
- **Editor (`lerGlb`):** guarda de quais vértices veio cada canto (`pares`) e devolve `item.quadros`.
- **Motor (`bichos_motor.py`):**
  - Toca os quadros com mistura entre o parado e a animação.
  - Calcula a transformação da peça por mínimos quadrados (`hcAfim`).
  - Procura o item também em `CATALOG`, porque o mapa não tem os .glb importados depois.
- **Testado:** 72 quadros lidos; prévia dos quadros com cabeça, orelhas e rabo mexendo; o ratinho anda, para e anima (w 0→1→0). A vista do escritório não foi conferida, porque o Chrome de teste não desenha a cena.

## S. Versão 24 (02/12/2026): erro "reading 'splice'" ao abrir
- **O que o David viu:** ao abrir o editor, a caixa "O cenário não conseguiu continuar · JavaScript: Cannot read properties of undefined (reading 'splice')".
- **Causa:** ao abrir, o painel aplica a última vista usada (Hoje/Pleno/Sênior) e esconde ou mostra a sala do sênior. Fazia isso com `E.changed(p)`, que trabalha no andar que está na tela. Aberto no térreo, as peças do 2º andar eram aplicadas no térreo: às vezes quebrava; quando não quebrava, podia estragar barreiras e triângulos do térreo.
- **Correção:** `salaSenior` em `editor_painel.js` usa `E.applyPiece(F, p)` com o 2º andar e `E.refreshGL(1)`.
- **Testado:** cópia local com o banco do David (backup em `14_backups/2026-12-02`): o erro aparecia antes; na v24 abre no térreo e troca Hoje/Pleno/Sênior 5 vezes sem erro e sem barreira quebrada.

## T. Versão 25 (03/12/2026): ferramentas do catálogo
- **✕ Tirar do catálogo:** passe o mouse num objeto do catálogo e clique no ✕. Ele some da lista (o que já está no escritório não muda). Os tirados ficam na categoria "🗑 Tirados do catálogo", com ↩ para voltar. A lista é salva em `objetos/extras` (`ocultos`).
- **📁 Categoria pela pasta:** ao abrir uma pasta de .glb, cada modelo entra na categoria com o nome da pasta onde está (ex.: `Cadeiras/cadeira_azul.glb` → "📁 Cadeiras"). Fica guardado em `extras.glb[].cat`.
- **🔁 Trocar por…:** novo botão na barra do objeto escolhido. Abre a janela de objetos (em "Todos"); o novo entra no mesmo lugar, altura e giro, e o antigo sai. Ctrl+Z duas vezes volta.
- **Equipe → ✋ Na mão:** saiu daqui. Agora fica no editor de animação (versão 19), com giro X/Y/Z. Ajustes antigos continuam valendo até serem refeitos lá.
- Testado no Chrome sem tela com banco simulado (tirar, voltar, trocar no mesmo lugar): sem erros. Publicada como versão 1796307484-cdbf.

## U. Versão 26 (04/12/2026): limpeza do catálogo e .glb que não se perde
- **Cozinha vazia (03/12):** o banco de arquivos da página não aceita .glb e o erro era engolido. Os .glb importados nunca foram guardados, só as posições, e a copa sumiu ao reabrir. Os 9 .glb da copa foram subidos por fora (upload_asset) e listados em `objetos/extras → glb`. O David confirmou que a cozinha voltou.
- **Correção no código:** `editor_painel.js` e `editor_juntar.js` agora guardam o .glb como texto base64 (`nome.glb.txt`, marcado `b64:true`) e avisam se não conseguirem guardar. O carregamento (`hceCarregarGlb`) entende os dois formatos.
- **Limpeza do catálogo** (pedido do David; revisão por imagem dos 507 objetos visíveis):
  - 12 duplicatas foram escondidas (`ocultos`): tampas de copo c/d, prato octogonal b, papéis 21/23/24/26/27/28, papel higiênico e pilha da série asset (iguais aos da série intake) e acessorio_retro_55 (= lixeira_31). As peças que já estão no escritório continuam lá.
  - 44 objetos com nome vago ou número ganharam nome descritivo (papéis, pastas, livros, canecas, sofás verdes, bebedouro_13 etc.). A lista fica em `11_codigo_fonte/editor_separado/limpeza_catalogo_0312.json`, e o `nomes_snake.py` aplica essa lista ao gerar a tabela.
- ~~Ainda falta: o jogo mostrar os .glb importados.~~ **✅ 04/12:** feito para a 1.4.0. Os scripts são `v140/glb_140.py` e a parte `_glb` do `editor_dados.py`; os detalhes estão no item 2.7 da lista da 1.4.0. O jogo lê os .glb com o mesmo `lerGlb` do editor, então a textura e o andar do rato funcionam. Isso resolve o D4 (.glb) e o H6 para os arquivos que estão em `objetos_para_incluir`.


## V. Versão 28 (04/12/2026): painel do objeto sem controles repetidos (parte 1 de 3)
Pedido do David: "tem muita informação nesse editor de cenário… muita coisa repetida". O pente fino é feito em três partes, cada uma com o OK dele: 1 painel do objeto, 2 Cenário e câmera, 3 Vida e Equipe.
- Parte 1 (feita com `edit_version` na versão publicada; a fonte `editor_separado/editor_painel.js` tem a mesma função `limparObjeto`, e o selo do `editor_ui.js` está em 28):
  - "Girar e espelhar" sai. O giro no chão fica só no Y do cartão 🔄 Giro X·Y·Z. Os dois Espelhar e a dica das portas vão para o cartão Giro.
  - "Ajustes avançados" sai. A inclinação fica só no X e no Z do cartão Giro. "Restaurar objeto" vai para o cartão do objeto selecionado.
  - "Tamanho e altura" vira "Tamanho". A altura do chão fica só no Y do cartão 📐 Posição.
  - Nada foi apagado: os botões antigos continuam na página, escondidos, e os cartões novos usam eles por dentro.
- Testado com uma cópia do painel montada à parte (a lógica e a ordem dos cartões). No editor publicado, quem confere é o David, porque o navegador do Claude não entra na conta dele.
- Versão 27 foi a do mouse do Sérgio (ver lista da 1.4.0, 5f.4).
- ✅ David conferiu a versão 28: "Ficou bom".

## W. Versão 29 (04/12/2026): aba "Cenário e câmera" arrumada (parte 2 de 3)
Feita com `edit_version` na versão publicada; a fonte `editor_separado/editor_painel.js` tem a mesma função `limparCenario`, e o selo do `editor_ui.js` está em 29. Nada foi apagado.
- "Arrastar câmera" sai: é o mesmo que "Mover a vista" do topo.
- Encaixes e proteção (David usa): dois grupos com chave liga/desliga e uma linha de explicação.
  - 👁️ Ver na tela: "Medidas das passagens" (antigo "Mostrar todos os vãos") e "Onde os personagens não passam" (antigo "Barreiras dos personagens").
  - 🔓 Liberar (só enquanto edita): "Encostar nas paredes" (antigo "Permitir encaixe em paredes") e "Mexer nas mesas e no sofá" (antigo "Liberar mesas e sofá": destrava as peças travadas pelo jogo; o "Bloquear objeto" do David continua valendo).
  - Com algo do grupo Liberar ligado, o título mostra "🔓 liberado".
- "Cópia em arquivo": Exportar e Importar JSON juntos, com o aviso novo ("O cenário fica guardado quando você clica em 💾 Salvar…").
- "Atalhos e dicas": "Como editar" e "Atalhos" juntos.
- "Recuperar uma versão" ganha aviso de que "Último cenário enviado" troca o cenário atual pelo do jogo.
- "Objetos ocultos" foi para o fim da aba Objeto.
- Ordem: Selecionar/Mover a vista, Seu ponto de vista, Encaixes e proteção, Cópia em arquivo, Recuperar, Atalhos e dicas, Ajuda e créditos. Os três últimos começam fechados (uma vez só; depois o editor lembra como o David deixou).
- Testado com uma cópia do painel (ordem, textos, chaves e o "🔓 liberado"). No editor publicado, quem confere é o David.
- ✅ David conferiu a versão 29: "Ficou boa".

## X. Versão 30 (04/12/2026): aba Equipe arrumada (parte 3a; a aba Vida vem depois)
Feita com `edit_version` na versão publicada; fontes locais iguais (`editor_painel.js` com `limparEquipe`, `editor_equipe.js`, selo 30). Nada foi apagado.
- O cartão "✋ Na mão", que era só um aviso, virou um botão no fim da Animação: "✋ Objeto na mão → editor de animação".
- O cartão "📍 Lugar" saiu. O "Mudar lugar (clique no chão)" foi para o topo do painel antigo, que agora se chama "📍 Lugar de <pessoa>" (`window.hceLugar`, `hceLugarAtivo`, `hceEquipeNome` no editor_equipe.js).
- A caixa "Personagem" do painel antigo ficou escondida: ela já seguia a pessoa escolhida na lista da Equipe.
- O texto técnico comprido (graus, "Exporte o layout", "Sérgio/Marcos…") virou "Altura 0 = no chão. Clique em Aplicar posição para valer." A frase "A equipe do andar…" saiu.
- "Sequência · <pessoa>" virou "🚶 Trajeto de <pessoa>":
  - a lista "Clips disponíveis: …" saiu; o aviso de quando falta o andar continua;
  - "Repetir rota" virou chave, com a linha "Ao chegar no último ponto, volta para o primeiro.";
  - os botões ficaram em dois grupos, 📌 Pontos e ▶️ Testar ("Testar rota aqui", "Parar / Resetar", "▶ Ver no jogo", que é o antigo "Executar sequência no jogo");
  - o texto ficou "O trajeto procura passagem livre. Clique em 💾 Salvar para guardar o trajeto."
- "🖱️ Mouse da mesa" começa fechado (uma vez só).
- Testado com uma cópia do painel. No editor publicado, quem confere é o David.

## Y. Versão 31 (04/12/2026): aba Vida (parte 3b, fim do pente fino)
Feita com `edit_version` na versão publicada; fonte local igual (`editor_vida.js`, selo 31). Nada do que o David salvou muda.
- "Som ao chegar" e "Efeito" viraram um cartão só, "🔔 Ao chegar".
  - Se o objeto do lugar tem som próprio (aba Cenário, "quando usam"), o cartão mostra "Toca o som do objeto: <nome>" com ▶ Ouvir. É esse som que o jogo toca (`hceChegou`). A escolha do tipo fica num "Som de reserva", fechado, que vale para os outros lugares do mesmo tipo sem som próprio.
  - Sem som próprio (celular no corredor, banheiro, conversa), a caixa continua, agora chamada "Som deste lugar".
  - O objeto do lugar é achado como no jogo: mesma peça pelo nome, a mais perto do alvo (`somDoObjeto`).
- A opção "🗄️ Gaveta abrindo" saiu do Efeito (não fazia nada no jogo). Se algum tipo já estiver com ela, aparece marcada como "não faz nada no jogo".
- "Quanto tempo" (e o tempo do banheiro e do sofá): cada barra com o nome, mínimo e máximo, e o valor ao lado. O NPC sorteia um tempo entre os dois.
- Testado: sintaxe do arquivo inteiro, a busca do som do objeto (máquina com som próprio, cafeteira sem, ponto fixo) e as barras. No editor publicado, quem confere é o David.
- Observação: na aba Vida, "◀ Antes" e "Depois ▶" mudam a ORDEM do passo (não só navegam). Ficou como estava.
- ✅ David conferiu as versões 30 e 31: "Ficaram boas". O pente fino do editor de cenário (partes 1 a 3) está fechado.

## Versão 47 (26/12/2026): mudar a pessoa de lugar

- **Defeito 1:** depois do clique no chão, os campos X e Z ficavam com o valor antigo, e "Aplicar posição" (ou − e +) levava a pessoa de volta. Consertado.
- **Defeito 2:** ao escolher alguém do outro andar, o cartão "Lugar de ..." mexia na primeira pessoa daquele andar (dizia Eduardo e mexia no Arnaldo). Consertado e conferido com as 15 pessoas.
- Botões à vista: na Vida, "📍 Mudar <pessoa> de lugar"; no topo do painel, o mesmo botão e "💬 Lugar da conversa com o jogador".
- O jogo ignora lugar de conversa a 3 metros ou mais da pessoa: o editor agora não deixa marcar e avisa se o ponto salvo ficou longe.
- **Pendente do David:** marcar de novo o lugar da conversa da Helena (no cenário salvo em 25/12 está a 12,7 m dela, por causa do defeito 2).
