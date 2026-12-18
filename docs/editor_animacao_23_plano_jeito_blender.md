# Editor de animação — plano do jeito novo (estilo Blender, simplificado)

Pedido do David (17/12/2026): estudar como o Blender edita animação e trazer para o nosso editor o que for necessário. Regras:
1. ferramentas simplificadas ao máximo;
2. interface que ajude a editar: confiável, dinâmica, que se aprende deduzindo;
3. quem usa é o David, sem curso de animação.

Este documento é a **etapa 1** (o plano). Nada no editor foi mudado ainda.

## 1. Por que o editor atual atrapalha

Em 16 e 17/12, o David salvou 111 vezes no Caio e 31 na Bianca. O banco mostra o problema:

- No "Caio bebendo", o antebraço esquerdo tem **7 correções sobrepostas** no mesmo trecho. O editor **soma** todas elas. Mexer numa muda o resultado das outras, e o braço treme ou volta.
- Cada ajuste pede antes uma escolha de "Vale para" (Toda / Até o fim / Só perto) e cria uma camada nova, em vez de mexer na pose que está na tela.
- Há correções que não fazem nada, como a coxa esquerda da Bianca, que ficou zerada. O David mexe, e nada muda.

Ou seja, o editor não é **dedutivo**: o que se vê na tela não é o que se está editando.

## 2. Como o Blender faz (o essencial)

| No Blender | O que é | Leva para o nosso? |
|---|---|---|
| **Pose Mode** + círculos de giro | Tocar num osso e girar | Sim (já temos) |
| **Keyframe** (tecla I) e **Auto Keying** | A pose num momento vira uma marca; mexer com o auto ligado já cria ou troca a marca | **Sim. É a base do jeito novo.** Fica sempre ligado. |
| **Interpolação** (Bezier, Linear, Constante) | Entre duas marcas o movimento é calculado sozinho, entrando e saindo suave | Sim. Por padrão é suave, e a opção "segura parado" fica no ajuste fino. |
| **Extrapolação constante** | Antes da primeira marca e depois da última, vale a pose da marca | Sim. Com **uma marca só, a correção vale na animação toda**, que é o "corrigir uma vez" que o David pediu em 06/12. |
| **NLA, camada aditiva por cima do mocap** | O movimento do Mixamo fica intacto embaixo, e as correções são uma camada somada por cima | Sim, por dentro. O David não precisa saber disso. "Voltar ao original" é sempre possível. |
| **Dope Sheet** | Linha do tempo com as marcas de cada osso, que se arrastam, copiam e apagam | Sim, simplificada: uma linha por parte do corpo que já tem marca. |
| **Graph Editor** (curvas) | Ajuste fino de curvas de velocidade | **Não.** É coisa de animador profissional. |
| **Onion skin e Motion paths** | Ver por transparência a pose de antes e de depois, ou o caminho da mão | Sim: um botão "👻 Fantasma", que mostra a pose da marca anterior e da seguinte. |
| **Copiar e colar pose / colar espelhada** | Copiar a pose de um lado para o outro | Sim: "Copiar pose" e "Colar espelhado" (esquerda ↔ direita). |
| **Restrição IK e trava de pé** | Prender o pé no chão ou a mão na mesa para não escorregar | Sim (já temos "bloquear pontos"), mas vira uma marca na linha do tempo: "preso daqui até ali". |
| **Child Of** (objeto preso na mão) | O objeto segue a mão | Sim (já temos "objeto na mão"). |
| **Desfazer** (Ctrl+Z) | Voltar um passo | Sim, com Ctrl+Z e Ctrl+Y e botões ↶ ↷ na tela. |
| Camadas, drivers, shape keys, NLA visível, Breakdowner | Ferramentas de profissional | **Não.** |

Fontes: notas de versão do Blender 5.0 (animação e rig) e a documentação de "layered actions" em developer.blender.org. As camadas de animação ainda estão sendo feitas no próprio Blender, por isso no nosso editor a camada de correção fica por dentro, sem aparecer.

## 3. Como fica o nosso editor

### O jeito de editar, em uma frase
**Pare no momento, toque na parte do corpo, gire. Pronto: ficou uma marca ali.**

- **Uma marca** numa parte vale para a animação toda.
- **Duas ou mais marcas** fazem a parte ir de uma pose para a outra, suave.
- Mexer de novo no **mesmo momento** troca a marca, sem empilhar.
- O "Vale para" sai. O "Até o fim" e o "Só perto" deixam de existir, porque viraram consequência das marcas.

### A tela (de cima para baixo)
1. **Topo:** personagem e animação, ↶ ↷, 💾 Salvar e 📦 Mandar para o jogo.
2. **Centro:** o boneco grande, com duas câmeras se quiser. As partes que têm marca ficam com uma bolinha. A parte tocada ganha os círculos de giro.
3. **Embaixo:** a linha do tempo.
   - Faixa de cima: ▶ tocar, ⏸, quadro anterior e próximo, e "ir para a marca anterior ou próxima".
   - Uma linha para cada parte do corpo que tem marca, com ◆ nas marcas. Clicar vai até ela, arrastar muda o momento, e o botão direito ou a lixeira apaga.
   - O trecho com ponto preso aparece como uma faixa.
4. **Lado:** só aparece quando uma parte está tocada. Mostra o nome dela ("Antebraço esquerdo"), os botões ↺ "Tirar a marca daqui" e "Tirar todas desta parte", e o "Ajuste fino" fechado (graus exatos e "segura parado até a próxima").

### O que ajuda a deduzir
- **Ver antes e depois:** um botão "Original" que mostra o Mixamo sem correção enquanto está apertado.
- **👻 Fantasma:** a pose da marca anterior e da seguinte aparecem por transparência.
- **Aviso de atravessar** (se der para fazer leve): a parte do corpo fica vermelha quando entra na mesa ou na cadeira que estiver em cena.
- **Mensagens curtas na tela:** "Marca nova no antebraço esquerdo em 2,4 s", "Marca trocada", "Esta parte vale na animação toda (1 marca)".

## 4. O que já foi feito não se perde

- Antes de qualquer troca, copio o banco inteiro para um backup (`14_backups/<data>`) e para `animacoes_antigo/<npc>` no próprio banco.
- As correções antigas viram marcas. Em cada parte, leio o resultado **somado** atual nos momentos em que alguma correção começava ou terminava, e ponho uma marca ali. O movimento fica igual ao que o David via, só que sem a pilha.
- O "objeto na mão", o "mandar para o jogo", as "emprestadas" e a "sequência" continuam como estão.

## 5. Etapas (parar e esperar o OK em cada uma)

| Etapa | O que entrega | Como o David testa |
|---|---|---|
| 1 | Este plano | Lê e aprova ou muda |
| 2 | **Núcleo:** marcas, linha do tempo com ◆, desfazer, conversão das correções antigas | Numa **página de teste separada**, com cópia dos dados. O editor oficial não é tocado. |
| 3 | **Ajudas:** Original/corrigido, Fantasma, copiar e colar espelhado, ajuste fino | Na mesma página de teste |
| 4 | **Pontos presos** como faixa na linha do tempo, e o objeto na mão revisto | Na página de teste |
| 5 | **Troca oficial:** a página de teste vira o editor, mais backup, documentação e GitHub | O David corrige 1 animação de ponta a ponta e manda para o jogo |

O "Aviso de atravessar" entra na etapa 3 se ficar leve. Se pesar, fica guardado.
