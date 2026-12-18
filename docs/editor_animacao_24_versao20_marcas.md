# Editor de animação, versão 20: marcas (etapa 2 do plano 23)

Data: 18/12/2026. Situação: **página de teste**. O editor oficial (v19) não foi mexido.

## Links

- Página de teste (só Caio e Bianca, banco próprio): https://claude.ai/artifact/AV65HtPgCsppWbPNzqrpPd (slug `4cce3350-f9ef-400c-bdde-f71f886ae644`)
- Editor oficial, sem mudança: https://claude.ai/artifact/4Zmgnq8wS1oC4NF3GjUA6W
- Backup do banco oficial antes de começar: `14_backups/2026-12-18/banco_editor_animacao/animacoes.jsonl`

## O que mudou para o David

| Antes (v19) | Agora (v20) |
|---|---|
| Cada ajuste virava uma "correção" nova, empilhada nas outras | Cada ajuste é uma **◆ marca** num momento. Girar no mesmo momento muda a mesma marca. |
| "Vale para": toda, trecho, perto… | Sai. **Uma marca sozinha vale na animação toda.** Duas ou mais marcas: o movimento vai suave de uma para a outra (como no Blender). |
| Lista de correções difícil de entender | Linha do tempo com **uma linha por parte do corpo** e os ◆ onde há marca |

Como usar:
1. Pare no momento (linha do tempo ou ‹1 1›).
2. Toque numa parte do corpo e gire (eixos, barras ou botões de direção). Aparece uma ◆.
3. Vá para outro momento e gire de novo: aparece outra ◆. Entre as duas, o movimento fica suave.
4. Na linha do tempo:
   - clicar numa ◆ vai até ela;
   - arrastar a ◆ muda o momento;
   - o botão direito tira a ◆;
   - Delete tira a ◆ escolhida;
   - `[` e `]` (ou os botões ‹◆ ◆›) pulam de marca em marca.
5. Ctrl+Z desfaz tudo, inclusive arrastar e tirar.

Ajuste fino:
- escolher só um osso da parte;
- "Segurar parado até a próxima marca", que fica em degrau em vez de suave;
- digitar o momento exato da marca.

## Correções antigas

Ao abrir uma animação, as correções antigas **viram marcas sozinhas**, e aparece um aviso. O movimento continua igual.
- Os 📌 Manter pose e 🔒 Bloquear continuam como estavam. Na linha do tempo, eles aparecem como uma faixa vermelha fina embaixo.
- Conferido no Caio, comparando todos os ossos em 41 momentos de cada animação, v19 contra v20:

| Animação | Marcas | Maior diferença |
|---|---|---|
| Teclar | 8 (+1 bloqueio) | 0,03 cm |
| Sentar | 48 (+1 bloqueio) | 0,69 cm (ponta de dedo) |
| Sentado parado | 23 | 0,06 cm |
| Levantar | 28 | 1,46 cm (ponta de dedo, no último quadro) |
| Beber | 13 | 0,05 cm |

Fonte: medição feita no Chrome com banco simulado, 18/12/2026.

- O save só muda quando o David salva (💾). Nesse momento ele passa para a `versao: 4`, com `clips[id].marcas` e com os `ajustes` guardando só os 📌 e os 🔒.
- O jogo **ainda não lê** a versão 4. Por isso a v20 fica só na página de teste até a etapa 5, a troca oficial. Nessa etapa, o "Mandar para o jogo" passa a assar a partir das marcas.

## Formato da marca

`{id, parte, osso|null, t (s), q [x,y,z,w] (giro no espaço do personagem), pos? [x,y,z] (só "corpo"), segura?}`

- Os valores entre as marcas são interpolados no espaço de vetor de giro, com uma curva Hermite monotônica, que não passa do valor das marcas.
- Antes da primeira marca e depois da última, o valor fica parado.

## Arquivos

- `11_codigo_fonte/editor_animacao/parte8/v20_marcas.js`: modelo, curva e conversão.
- `11_codigo_fonte/editor_animacao/parte8/v20_patch.py`: aplica a v20 sobre o index da v19 (`... teste` põe o selo de teste).
- `11_codigo_fonte/editor_animacao/parte8/monta_teste_local.sh`: gera a página de teste e a cópia local com banco simulado.
- `13_editor_publicacao/editor_animacao_teste/`: a página de teste, com os arquivos de Caio e Bianca.

## Etapa 3 (18/12/2026, na mesma página de teste)

| Ferramenta | Como usar |
|---|---|
| 👁 Segure para ver o original | Já existia: enquanto você segura, aparece o Mixamo sem correção |
| 👻 Mostrar o original junto (azul) | Caixinha embaixo do botão. O original aparece em azul transparente por cima, só onde a correção mudou algo. Dá para comparar sem soltar nada. |
| 📋 Copiar · 📥 Colar · 🪞 Espelho | No cartão da parte. Copiar guarda a correção daquele momento. Colar põe igual em outro momento ou em outra animação. Espelhado passa do lado esquerdo para o direito, e do direito para o esquerdo. |
| ⚠ Aviso de atravessar | Faixa vermelha no alto da tela, na aba Poses: "Aqui a mão esquerda entra no tronco (uns 8 cm)". Confere a mão, os dedos e o antebraço contra o tronco e as coxas. |

Fonte: elaborado pelo autor (2026).

Como o aviso de atravessar funciona: o tronco e as coxas viram "tubos" medidos na malha do próprio personagem, e o aviso só aparece quando entra mais de 3 cm. É um aviso leve e não pega tudo. Por exemplo, ele não olha a cabeça, as pernas entre si, nem os móveis.

Conferido no Caio, em 21 momentos de cada animação:
- o aviso não apareceu em Teclar, Beber, Sentado parado e Levantar;
- em Sentar, apareceu num único momento;
- num teste com o antebraço dobrado para dentro da barriga, o aviso apareceu ("uns 8 cm");
- o espelho foi conferido medindo as mãos: o braço esquerdo levantado e colado espelhado no direito deu posições simétricas (57,9 e −57,2 cm para os lados).

Código: `11_codigo_fonte/editor_animacao/parte8/v20_etapa3.py`. O `v20_patch.py` chama esse arquivo sozinho.

## Ainda não feito (próximas etapas do plano 23)

- Etapa 4: pontos presos como faixa, e objeto na mão.
- Etapa 5:
  - troca oficial;
  - "Mandar para o jogo" a partir das marcas;
  - todos os NPCs;
  - backup;
  - GitHub.

### Ajuste de 18/12 (pedido do David: caixa grande e pouco espaço para as câmeras)
- Botões do cartão menores: uma linha `‹◆ · ◆› · ✕ Tirar · 🗑 Todas` e outra `📋 Copiar · 📥 Colar · 🪞 Espelho`.
- Linha do tempo enxuta: mostra só as partes que mudam com o tempo (2 ou mais marcas) e a parte escolhida. O botão `+N paradas` mostra as outras; `Só as que mexem` volta. Linhas mais baixas (11 px).
- Resultado: no Sentado parado a linha do tempo foi de ~200 px para ~45 px e as câmeras ficaram com esse espaço.

## Etapa 4 (18/12): pontos presos e objeto na mão como faixas

Código: `11_codigo_fonte/editor_animacao/parte8/v20_etapa4.py` (chamado pelo `v20_patch.py` depois da etapa 3). Página de teste: versão `1797607623-13a8`.

| Na linha do tempo | Cor | O que dá para fazer |
|---|---|---|
| 📌 pose mantida (ex.: "📌 Cabeça") e 🔒 pontos bloqueados ("🔒 8 pontos") | vermelho; a bolinha branca é o quadro copiado; a parte clara nas pontas é a entrada e a saída suaves | arrastar as pontas muda o começo e o fim; arrastar o meio leva a faixa toda; botão direito tira |
| ✋ Mão esq./dir. presa | azul, animação toda | botão direito solta (a caixinha de "Mãos no lugar" acompanha) |
| Objeto na mão (ex.: "📋 Prancheta") | verde | arrastar as pontas faz o objeto aparecer ou sumir em outro momento; botão direito deixa a mão vazia |

- As faixas ficam sempre acima das marcas, separadas por uma linha fina. A faixa vermelha fina que ficava embaixo saiu.
- Clicar numa faixa leva a tela para aquele momento e mostra um aviso com o que ela faz e de quando a quando.
- Tudo volta com Ctrl+Z. O formato do save não mudou (usa os mesmos `ini`, `fim` e `toda`).
- Checagem local (Teclar, Caio): ponta da prancheta arrastada para 4,93 s; fim da 📌 Cabeça para 10,6 s e depois a faixa inteira para 2,77–13,37 s; botão direito soltou a mão esquerda e desmarcou a caixinha; dois Ctrl+Z voltaram as duas mudanças; nenhum erro no console.

## Etapa 5 (18/12): troca oficial

- **Editor oficial agora é a versão 20:** https://claude.ai/artifact/4Zmgnq8wS1oC4NF3GjUA6W (versão `1797608578-af8c`). Só o `index.html` mudou; os arquivos dos 15 personagens continuam os mesmos.
- **Fonte:** `13_editor_publicacao/editor_animacao/index.html` é gerado por `py -I -X utf8 11_codigo_fonte/editor_animacao/parte8/v20_patch.py 11_codigo_fonte/editor_animacao/parte8/base_v19_index.html <saída>` (sem `teste`). A base v19 ficou guardada em `parte8/base_v19_index.html` e em `14_backups/2026-12-18/editor_animacao_v19_index.html`.
- **Banco:** backup dos 7 documentos em `14_backups/2026-12-18/banco_editor_animacao/animacoes.jsonl` (sem mudança desde a manhã). O Caio que o David salvou na página de teste às 12:12 (versão 4, com o braço e a mão direitos no Sentado parado) foi copiado para o banco oficial (`animacoes/caio`, versão 112); a cópia está em `14_backups/2026-12-18/banco_editor_animacao_teste/caio.json`. Os outros personagens continuam com as correções antigas e viram marcas sozinhos quando a animação é aberta (salvar grava a versão 4).
- **Mandar para o jogo:** não precisou mudar. O `assar` usa a mesma `poseCorrigida`, que já lê as marcas e as faixas; o jogo recebe os vértices assados, então não precisa ler a versão 4.
- **Checagem local:** os 15 personagens abriram sem erro; Patrícia · Beber converteu 16 marcas.
- Não fiz a cópia `animacoes_antigo/<npc>` dentro do banco, como dizia o plano: o backup no Drive guarda os mesmos dados, e os documentos antigos só mudam quando o David salvar.
- `offline.html` (abrir sem o claude.ai) ficou como estava: já era a versão 17.
- A página de teste (https://claude.ai/artifact/AV65HtPgCsppWbPNzqrpPd) continua no ar e pode ser apagada quando o David quiser.
