# Editor separado do Hook & Commit — requisitos (aprovados pelo David em 26/11/2026)

## O que o David quer
1. **Separado do jogo**, como o editor de animação. O jogo publicado não tem editor.
2. **On-line e só dele**: página privada, sem instalar nada.
3. **Claude dentro do editor**, como o Copilot no VS Code: tira dúvida e faz mudança quando ele pede.
4. **Intuitivo, rápido e fácil de mexer.**
5. **Cenário e objetos**:
   - catálogo para escolher, arrastar, girar, redimensionar, copiar e apagar;
   - **abrir uma pasta inteira de `.glb`** e trazer todos os modelos de uma vez;
   - **autonomia total**: importar, exportar, apagar e editar o tamanho de qualquer objeto.
6. **Chave da sala do sênior**: editar "sala como é hoje" e "sala do sênior" separadas, em qualquer momento.
7. **Equipe (o coração do editor — caprichar)**, para cada NPC:
   - escolher a **animação**;
   - escolher a **posição do personagem** (onde ele fica e para onde olha);
   - editar o **objeto na mão** (celular, papel, pasta…): qual objeto, posição, giro e tamanho na mão;
   - **testar na hora só o NPC escolhido** e depois **junto com os outros** (botão de esconder e mostrar os demais);
   - objeto com que ele interage e o ponto exato da interação; rotinas.
8. **Salvar**: ele salva no editor e Claude lê de lá para gerar a build; cópia em `.json` para baixar.

## Partir do editor de hoje (não começar do zero)
- Referências: memorial §25.3 e `documentacao_tecnica/editor_limites_e_grupos.md` (voltou do descarte em 26/11).
- Mantém: câmeras (4 isométricas, vista de cima, câmera livre, 3 zooms), ferramentas de objeto, proteções (contorno, barreiras, aviso de parede/sobreposição), cotas dos vãos, catálogo, JSON de layout v13 (layouts antigos continuam abrindo).
- **NPCs e trajetos de hoje precisam melhorar MUITO** (David, 26/11). Hoje: posição, direção, altura, proporções, cores e modelo; trajetos com pontos, movimento, espera e giro. A parte da equipe será refeita como o coração do editor (item 7 acima), incluindo as rotinas encadeadas já aprovadas no memorial (levantar → ir ao arquivo → abrir a gaveta → procurar → fechar → voltar).

## Decisões de 26/11
- **Quando cada rotina acontece** (horário do dia e momento da história) **é definido por Claude**, seguindo a trama. No editor isso aparece só como informação.
- **Visual**: layout amigável, poucos comandos (o David não é profissional da área), botões e fontes atraentes, nada formal nem chato. Inspirar-se nos editores consagrados, mas sem exagero.

## Ideia do David (26/11): juntar objetos repetidos num só
- Ex.: fileira de livros copiados um ao lado do outro. Botão **"🧩 Juntar em um só"**: selecionar vários (Shift+clique ou caixa) → vira um objeto único (o jogo desenha de uma vez; menos memória; move tudo com um clique).
- Opção **"tirar faces escondidas"**: apaga as faces que se encostam (laterais entre livros, fundo contra a estante).
- Os modelos 3D já são só "casca" (superfície); o ganho é em memória e desenho, não tanto no tamanho do arquivo (cópias já só referenciam o original).
- Entra na parte de cenário, depois do básico.

## Câmeras e vistas
- **Manter todas as câmeras e vistas que o editor de hoje tem** (o David usa todas).
- Prévia em 3D ao lado também pode.
- A proposta de editar só pela planta vista de cima foi **recusada**.

## Como Claude vai fazer (por partes, parando para o OK em cada uma)
1. **Pesquisa** de editores de jogos (Age of Empires, StarCraft, Warcraft III, The Sims, RPG Maker, Prison Architect…), trazendo só as ideias que servem.
2. **Esboço em imagem** das telas para aprovar.
3. **Construção**:
   - base: cenário com as câmeras de hoje, dois andares, catálogo com miniaturas, pasta de `.glb`, desfazer/refazer;
   - equipe: animação, posição, objeto na mão, teste isolado/com todos, pontos de interação, rotinas;
   - chave da sala do sênior;
   - assistente Claude e salvar (banco da página + `.json`).
4. **Publicação** como página privada no claude.ai (Artifact).

Fonte: elaborado pelo autor (2026).

## Sons nos objetos (pedido do David, 26/11/2026)

- No editor de cenário, poder **escolher um som para cada objeto**: impressora imprimindo, máquina automática soltando a lata, xerox, bebedouro / água, porta etc.
- David adiciona os próprios arquivos de som (mp3 ou wav): o editor guarda o arquivo e liga ao objeto.
- Opções por objeto: qual som, volume, se toca **quando alguém usa** o objeto (NPC ou jogador) ou **em volta, sem parar** (ex.: zumbido do servidor), e até que distância se ouve.
- Botão ▶ para ouvir na hora, dentro do editor.
- Entra na **parte 3 do editor** (objetos vivos), junto com os efeitos (folha saindo da xerox, lata caindo da máquina).
- Os sons respeitam o volume do jogo (que começa pela metade) e o botão de som do jogador.
