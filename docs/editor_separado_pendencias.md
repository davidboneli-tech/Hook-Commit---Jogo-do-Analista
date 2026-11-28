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
| C8 | "Juntar em um só". | ⚠️ "Agrupar seleção" e "Separar conjunto" do antigo já movem tudo junto. Fundir em uma peça só e tirar as faces escondidas ainda não foi feito. |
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
