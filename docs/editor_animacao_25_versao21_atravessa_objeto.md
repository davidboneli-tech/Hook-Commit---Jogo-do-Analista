# Editor de animação · versão 21: aviso de quando o corpo atravessa o objeto (19/12/2026)

Pedido do David em 19/12: "você consegue identificar quando um membro do npc transpassar um objeto?" Depois ele respondeu "Pode colocar".

## O que faz

- Só funciona com um **objeto do cenário** na tela (o seletor ao lado do personagem: mesa, sofá, xerox…). O objeto na mão (copo, celular) fica de fora.
- O editor confere a animação de 0,1 em 0,1 s, em segundo plano. Ele usa 1 de cada 3 pontos da malha do personagem.
- Para cada parte do corpo que entra mais de 1,5 cm no objeto, aparece uma linha laranja **"⚠ Parte"** na linha do tempo, com os trechos em que ela entra. Vão no máximo 5 linhas, das que entram mais fundo para as que entram menos.
- **Clicar num trecho** leva a tela ao pior momento dele e mostra um aviso, por exemplo: "⚠ Mão dir. entra em 🖥️ Mesa com computador de 2,7 s a 3,5 s (até 5 cm, aos 3,0 s)".
- O botão direito não apaga o aviso, porque ele é só informação. O aviso some sozinho quando a correção tira a parte de dentro do objeto.
- Depois de cada mudança, o editor espera 0,7 s sem mexer e confere de novo.
- **Nada muda no save nem no jogo.** Quem corrige é o David, com as marcas (veja a memória "postura e atravessar").

## Como conta

- **Ponto dentro:** a primeira face do objeto logo acima do ponto está virada para cima, o que quer dizer que o ponto está do lado de dentro dela. Isso pede um objeto fechado com as faces viradas para fora, e é assim que vêm os objetos do editor de cenário.
- **Quanto entrou:** é o menor caminho para sair do objeto, olhando para os 6 lados (x, y e z).
- **Parte do corpo:** é o osso que mais move aquele ponto (`parteDoOsso`). Os dedos contam como Mão.

## Teste (19/12, cópia local com o banco do backup)

No Caio · Teclar:

| Objeto | O que o aviso mostrou |
|---|---|
| 🪑 Mesa e cadeira | Perna dir. 5 cm no painel da mesa; mão, antebraço e dedos dir. 2 cm |
| 🖥️ Mesa com computador | Coxas, mão, dedos e antebraço dir. em trechos; por exemplo, a mão dir. entra até 5 cm aos 3,0 s |

Também conferido: tirar o objeto faz as linhas sumirem, e o console ficou sem erros.

A primeira medida usava a distância até a face de cima, e o encosto da cadeira dava 32 cm. Ela foi trocada pela profundidade nos 6 lados.

## Fonte

- `11_codigo_fonte/editor_animacao/parte8/v21_atravessa_objeto.py`, com a função `aplica_v21(troca)`, chamada pelo `v20_patch.py` depois da etapa 4. Ela também troca o selo para "versão 21".
- Para gerar: `py -I -X utf8 v20_patch.py base_v19_index.html <saída> [teste]`

## Onde está

- **Página de teste** (Caio e Bianca), atualizada em 19/12: https://claude.ai/artifact/AV65HtPgCsppWbPNzqrpPd
- **Editor oficial: v21 desde 19/12** (OK do David: "Pode passar"). https://claude.ai/artifact/4Zmgnq8wS1oC4NF3GjUA6W, versão viva `1797727432-e6d2`. Só o index.html mudou; o index da v20 ficou guardado em `14_backups/2026-12-19/editor_animacao_v20_index.html`.
