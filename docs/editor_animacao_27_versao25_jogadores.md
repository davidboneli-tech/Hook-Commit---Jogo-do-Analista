# Versão 25: os 6 jogadores juniores no editor (31/12/2026)

- Entraram Jogador A, B, C e Jogadora A, B, C (só júnior), com 11 movimentos cada: teclar, sentar, sentado parado, levantar, andar, parado, beber, xerox, botões da máquina, pegar e gaveta de baixo.
- Código em `11_codigo_fonte/editor_animacao/parte10`. Banco: `animacoes/jogador_<ma|mb|mc|fa|fb|fc>`.
- Os movimentos vão num arquivo só por pessoa (`pequenos.json`) e os corpos com menos casas decimais, porque **o editor inteiro só pode ter 256 MB**. Está em 243,6 MB: pleno e sênior não cabem do mesmo jeito.
- Beber das jogadoras: movimento da Lúcia com o quadril 2 cm mais alto (ela usa salto).
- Gaveta de baixo: pasta na mão esquerda a partir de 9,5 s.

## Revisão dos movimentos não editados (401 abertos sem erro, 124 com aviso)

| Movimento | Quem | O que aparece |
|---|---|---|
| Xerox das mulheres (`using_a_fax_machine`) | 7 colegas e 2 jogadoras | corpo, pernas e braços 6 a 15 cm dentro da máquina |
| Xerox dos homens (`sending_fax`) | 5 colegas e 3 jogadores | braço direito 7 a 12 cm dentro da máquina |
| Beber | 9 colegas e 6 jogadores | sem copo; pés 2 a 3 cm no chão em 2 jogadoras |
| Sentar, levantar e teclar | 6 jogadores | sentam uns 50 cm fora da cadeira, flutuam 3 a 5 cm, pernas na mesa |
| Sentado parado e conversar sentado | 6 jogadores e 14 colegas | flutuam 2 a 6 cm, corpo ou pernas 2 a 6 cm no móvel |
| Máquina e pegar | 6 jogadores e Caio | mão no vidro, sem lata |
| Gaveta de baixo | 6 jogadores | braço 5 a 10 cm no próprio corpo |
| Celular | Bianca, Eduardo, Helena, Lourdes, Roberto (movimentos que não estão no jogo ou já trocados) | sem o celular na mão |
| Andar | Lourdes flutua 4 cm; 2 jogadores com pés 2 a 3 cm no chão | os outros 18 sem aviso |

A revisão automática mede pés, móveis, corpo e objeto na mão. Ela não julga se o gesto é natural. Lista completa: `14_backups/2026-12-31/revisao_movimentos.json`.

## Movimentos arrumados em 31/12/2026 (pedido do David: "pode arrumar os movimentos")

Gravados no editor e relidos do banco, iguais. Nenhum está aprovado ainda: esperam o "gostei" do David. Imagens 46, 47 e 48.

- **Xerox (16):** Caio, Roberto, Sérgio, Diego, Bianca, Camila, Helena, Lúcia, Patrícia, Renata, Tereza, Jogadores B e C, Jogadoras A, B e C. O do Marcos já estava bom e aprovado. Sobras: Patrícia, braço esquerdo 4 cm aos 3,8 s; Jogadora C, braço direito 6 cm aos 3,3 s.
- **Beber com copo (14):** Sr. Arnaldo, Camila, Diego, Marcos, Patrícia, Renata, Roberto, Sérgio, Tereza, Jogadores B e C, Jogadoras A, B e C. O da Lúcia, aprovado, não foi tocado.
- **Sentar, levantar e teclar (5):** Jogadores B e C, Jogadoras A, B e C. Sobras de passagem: Jogadora C ao sentar, braços 4 a 6 cm no corpo por volta de 1,3 s; Jogador B ao levantar, braço 5 cm em 1,1 s. Ficaram assim para a mão não dar tranco.
- **Jogador A não foi gravado:** o David estava editando o Teclar dele na hora. Os acertos (xerox, beber, sentar, levantar) estão prontos em `14_backups/2026-12-31/para_gravar_xerox_beber/jogador_ma.json`; juntar com o que ele salvar, sem trocar o Teclar dele.
- Backup do banco: `14_backups/2026-12-31/banco_editor_animacao/` (antes, antes_2 e depois).

### Celular do Marcos em todos (31/12/2026, 17h50)

- David cobrou: o celular do Marcos era para **todos**. De manhã eu só tinha posto em quem já telefonava, e Bianca, Lúcia e Patrícia ficaram com o gesto próprio. Imagem 49.
- `marcos~talking_on_a_cell_phone`, marcado em `celular_pe`: Sr. Arnaldo, Eduardo, Camila, Bianca, Lúcia, Patrícia e os 6 jogadores, sem aviso no editor. Helena e Lourdes já usavam. Caio, Diego, Renata, Sérgio e Tereza têm a mesma gravação no corpo deles.
- **Roberto gravado às 17h56**, depois que o David terminou. O beber dele, refeito e aprovado pelo David (vaga `drink_pe`), ficou como ele salvou.
- **Jogador A:** gravados também xerox, beber, sentar e levantar; o Teclar do David ficou como ele salvou.
- **Para a 1.7.1:** conferir no código do jogo quem já tem cena de celular; quem não tiver só usa o movimento se o David quiser uma cena nova.

## Versão 26: pegar a lata e sentado parado (31/12/2026, 18h26)

- **Pegar a lata (21 pessoas).** Movimento novo, só para a máquina automática. O "Picking Up Object" do Mixamo que o David mandou é o mesmo que já estava no editor: pega na altura do peito, sem se inclinar. A primeira tentativa agachava demais e o David cortou ("não precisa tudo isso para pegar uma lata"). Ficou assim: inclina de leve, leva a mão direita à máquina, sobe com a lata na mão. 3,75 s; a lata aparece em 1,35 s. Script: `11_codigo_fonte/editor_animacao/parte11/monta_pegar_lata.py`.
- A mão para a cerca de 70 a 80 cm do chão, um pouco acima da gaveta da máquina, porque ninguém se agacha. Sobra: em alguns homens e na Jogadora A a mão fica 7 a 9 cm antes da máquina, senão a cabeça encostaria no vidro. Eduardo, pés 2 cm no chão.
- Os colegas emprestam de `jogador_ma~pegar` (homens) e `jogador_fa~pegar` (mulheres). O `pegar` antigo do Caio saiu da lista.
- **Apertar os botões da máquina:** todos os colegas emprestam do Caio (`caio~maquina`). Sobra de 2 a 4 cm do corpo no vidro em alguns.
- **Sentado parado:** arrumado em 20. Renata, Lúcia, Tereza, Camila, Helena e Bianca emprestam da Patrícia, e o Sr. Arnaldo do Marcos, porque o deles cruzava a perna no tampo ou atravessava o encosto. Caio não foi tocado (ajuste do David). O "Conversar sentado" aprovado do Sr. Arnaldo não foi tocado. Sobras: Roberto 5 cm, Sérgio 3 cm.
- **Menu:** os emprestados e o Sentado parado aparecem em "Principais"; quando há dois iguais, o emprestado diz de quem é.
- O David salvou nesse meio tempo: Teclar dos Jogadores B e C e Andar da Jogadora B, marcados para o jogo. Tudo preservado.
- Imagens 51 e 52. Nada disso está aprovado: espera o "gostei".

## Versão 27 (31/12/2026): "Pegar a lata" com o Picking Up do David
- Troca o movimento montado na versão 26 pelo "Picking Up" do Mixamo que o David baixou. Publicação `1798755689-5edb`.
- `parte11/corta_picking_up.py` para a descida na altura da gaveta (3,25 s; pega em 1,0 s) e `parte11/dedos_da_lata.py` põe os dedos do movimento anterior. Depois, no editor: corpo afastado, mão direita levada à gaveta (cerca de 50 cm do chão) e lata em pé no fim.
- Só o clipe `pegar` mudou: 6 jogadores e os emprestados dos 15 colegas. Nenhum tranco. Banco relido: igual nas 21 pessoas.
- Sobras: cabelo ou testa até 4 cm no vidro; mão 6 a 10 cm antes da gaveta nos Jogadores A e C, Jogadoras A e B, Bianca, Renata, Roberto e Sérgio.
- Cópias: `14_backups/2026-12-31/editor_animacao_antes_picking_up/` e `banco_editor_animacao/antes_para_gravar_picking_up.jsonl`. Imagem 55.

## Aprovações de 31/12/2026
- **Aprovação geral (31/12, "Aprova todos"):** sentar, levantar, beber, xerox, jogadores na cadeira, celular do Marcos e sentado parado (imagens 42, 44, 46 a 49 e 52) aprovados e marcados no editor. Inclui o Jogador A, que não aparece nas imagens 46 a 48.
  - **Ainda sem aprovação:** apertar os botões da máquina (colegas, Jogador C, Jogadoras B e C); Teclar do Caio, da Helena e do Jogador A (ajustes do David); gaveta de baixo dos 6 jogadores (imagem 45); "procurando arquivo" da Renata nos colegas (imagem 43, pedido do David).
  - Pronto para a 1.7.1 quando o David disser que terminou as animações.
- Banco relido e igual. Cópias em `banco_editor_animacao/antes_aprova_todos.jsonl` e `depois_aprova_todos.jsonl`.

## Versão 28 (31/12/2026): mão esquerda do Caio
- **56. Mão esquerda do Caio (31/12):** o David mostrou a mão torta em "Abrir o arquivo (de Renata)". Eram dois defeitos do esqueleto do Caio: o polegar preso ao osso dos outros dedos (esticava como um palito) e o osso dos dedos rodado 108 graus em relação ao dos outros 20 (dedos de lado em todo movimento emprestado, e também em "Apertar os botões da máquina"). Corrigidos no editor, versão 28. Conferi 9 movimentos dele e o "Teclar do Caio" em 8 colegas. Imagem 56.
  - **Na 1.7.1:** o Caio precisa ser assado de novo a partir do editor (malha corrigida em `p/caio/modelo.json`), em todos os movimentos, porque o jogo ainda usa o polegar antigo.
  - Sobra que já existia: "Sentado parado" do Caio não foi arrumado (flutua 6 cm).
- Publicação `1798758121-4508`. Scripts: `parte11/polegar_do_caio.py` (225 pontos do modelo) e `parte11/dedos_do_caio.py` (função `dedosDoCaio` no `index.html`). Cópia de antes: `14_backups/2026-12-31/editor_animacao_antes_mao_caio/`.
