# Editor: limites, sobreposição e grupos

15/10/2026

- Contorno verde: projeção das dimensões da peça selecionada, sem margem de navegação. Linhas finas ajustadas ao zoom; não desenhar todos os móveis por padrão.
- Barreiras dos personagens: opção azul separada, exibindo os obstáculos com a folga de raio 0,23 m usada pela navegação. Nenhuma colisão de jogo foi reduzida.
- Aviso persistente ao selecionar uma peça que ultrapassa parede/borda ou apresenta possível sobreposição com outra peça; cor coral no contorno. Sobreposição usa volume delimitador em X/Y/Z: apoiar um livro sobre a mesa sem entrar nela não gera aviso. Geometrias côncavas podem exigir inspeção visual; o aviso não bloqueia encaixes intencionais.
- Deslocamentos novos que aumentariam invasão de parede são limitados. O caminho do arraste também é amostrado para evitar saltar através da parede. Peças já sobrepostas podem ser recuperadas.
- Selecionar vários: checkbox para celular ou Shift+clique no computador. Selecionar peças já posicionadas, cópias e catálogo e usar Agrupar. Posição e modelos preservados.
- Conjuntos de usuário: mover, girar em passos de 90° e alterar altura juntos. Separar conserva as posições atuais. Dimensões, inclinação, cópia, restauração e exclusão individuais exigem separar primeiro. Agrupar/separar limpa o histórico de desfazer para evitar referências inconsistentes.
- Conjuntos são preservados no rascunho, exportação/importação e saves por meio do layout versão 13, campo conjuntos. Formatos anteriores continuam aceitos.

Validação: scripts/test-editor-bounds.mjs executa funções reais de geometria, grupo e importação/exportação em VM; teste de sobreposição com altura, movimento, rotação, bloqueio de parede e separação; compilação dos scripts. DATA e HC_LAYOUT_PADRAO comparados com a versão anterior e preservados. Sem QA visual em navegador neste ambiente; conferir linhas e seleção no celular.

## Correção de abertura — 15/10/2026
A reorganização visual do editor removia o aviso hc-placement-warning e o checkbox hc-multi-select. A atualização inicial acessava textContent em um elemento ausente e interrompia o carregamento. Ambos agora são preservados no painel final. Regressão testada com a montagem real do DOM e updateEditUi sem seleção, com objeto selecionado e ao desselecionar. Teste scripts/test-editor-mount.mjs.

## Aviso compacto e novo layout — 15/10/2026 19h45
Corrigida a expansão do aviso no flex principal do editor. Agora é um details recolhido, em faixa compacta, dentro da página rolável de objetos. Clique em Conferir encaixe/Limite de parede abre detalhes limitados a 116px, sem cobrir os controles. Mantém abertura durante atualizações da mesma seleção e recolhe quando a seleção/aviso muda. Teste DOM de posicionamento e interação atualizado. Sem verificação visual renderizada.
Layout enviado pelo usuário (layout-hook-commit - Copia.json) incorporado integralmente como HC_LAYOUT_PADRAO, incluindo paredes, portas, móveis, exclusões, bloqueios, NPCs e conjuntos. Cópia de referência em layouts/layout-aprovado-2026-10-15-1945.json. JSON comparado por igualdade estrutural com o padrão embutido; DATA original preservado.

## Duplicação de conjuntos e encaixe autorizado em parede — 15/10/2026
Duplicar agora copia todas as peças do conjunto, preserva disposição/rotação/escala/altura e cria um conjunto independente. Desfazer remove a duplicação inteira. Exportação/importação mantém origens e associação do novo conjunto.
No aviso recolhível de parede, Continuar assim mesmo habilita Permitir encaixe em paredes para esta sessão de edição. O usuário continua posicionando após confirmar. Checkbox também disponível em Layout > Visualização e proteção, permitindo luminárias inseridas do catálogo. Proteção é reativada ao entrar/sair do editor. Aplicável a arraste, giro, dimensões, inclinação e inserção; limite externo do andar continua protegido. A regra de aceitação do editor fica separada dos diagnósticos de sobreposição e da navegação dos personagens. Não modifica geometria nem obstáculos existentes por si só. Aviso aberto tem altura máxima de 154px com rolagem; recolhido continua compacto.
Testes de geometria, duplicação/desfazer/importação, confirmação e montagem do painel passaram. Padrão embutido continua exatamente igual ao JSON enviado pelo usuário. Sem QA visual renderizado neste ambiente.

## Cotas dos vãos — 15/10/2026
Opção Mostrar medidas dos vãos em Layout > Visualização e proteção. Cotas em metros, com vírgula e duas casas decimais; medem o espaço entre faces de segmentos de parede alinhados, sem desconto de batente e sem tratar móveis como paredes. Inclui paredes duplicadas. Detecção automática para aberturas ortogonais entre 0,25 e 4,00m; não substitui cotagem completa de cômodos. Trechos intermediários e cruzamentos de parede invalidam falsos vãos.
Cotas SVG acompanham a mesma projeção/câmera de cada quadro, recalculam com mudanças nas paredes, têm linhas finas e não recebem eventos de ponteiro. Textos que se sobreporiam ou vãos muito pequenos na tela são ocultos; aproximar a câmera revela as medidas. Vista de cima recomendada para conferir portas. Somente editor; desativar o checkbox ou voltar ao jogo oculta as cotas.
Validação: testes com geometrias conhecidas de 0,70/0,80/1,00m, paredes desalinhadas, segmentos intermediários, emendas, paredes movidas/duplicadas e DOM/projeção/unidades. Layout recebido exercitado com funções reais: 7 vãos no térreo e 6 no superior. Tests de montagem e geometria do editor passaram. Sem navegador renderizado nesta verificação. Implementação dist/game/editor-measures.mjs e teste scripts/test-editor-measures.mjs. DATA e HC_LAYOUT_PADRAO preservados.

## Interface de edição — 18/10/2026
Painel Explorar oculto durante edição. O controle real de troca de andar, com os mesmos IDs e ouvintes, é movido para Layout > Andar do escritório ao editar e devolvido a Explorar ao voltar ao jogo. Removido botão de teste da pausa de Marcos; rotina e balões continuam funcionando.

No modo jogo, controles direcionais da câmera retirados. Ações Minha mesa, Computador e Levantar transferidas para o cabeçalho; em telas estreitas ocupam uma segunda linha centralizada. Botões existentes e suas ações preservados.

## Zoom por toque e sala de reunião do canto — v51, 18/10/2026

No celular, o gesto de dois dedos controla zoom e deslocamento somente na edição. No jogo, o gesto é consumido sem zoom de navegador nem ordem de caminhada. Um dedo mantém a seleção/arraste no editor e o deslocamento do jogador. O segundo dedo cancela o arraste em curso, inclusive sua última transformação. Trocar de modo limpa o gesto.

Reunião 1 no superior: retirada a parede frontal marcada com X (átomos 1-4 e 1-5); o fechamento lateral X=4,08 avança até Z=4,727. Porta de corte aberta, em azul acinzentado, com vão de 1,10 m entre Z=3,10 e 4,20. Paredes novas fixas, na altura de corte de 1,078 m. O corredor restante fica do lado direito. Mesas, cadeiras, NPCs e demais divisórias preservados.

Migração aplicada também ao importar layouts anteriores: não renumera átomos, não troca IDs de móveis, elimina as duas barreiras antigas e acrescenta as novas. A arquitetura fixa é montada separadamente da malha editável; importar/restaurar não recria a parede retirada. Porta inicialmente aberta; ainda não há animação de abrir/fechar.

Validação: test-editor-touch.mjs (zoom, âncora, cancelamento, terceiro dedo, retorno ao toque simples e bloqueio no jogo), test-meeting-room.mjs (IDs, peças/grupos preservados, máscara exata de 144 triângulos, passagem com folga de personagem e persistência das colisões) e test-editor-bounds.mjs. HTML portátil reconstruído. Sem inspeção visual em navegador ou teste físico no celular nesta sessão.

## Recuperação após reset acidental — v52

Cenário padrão atualizado com o layout do backup validado de David de 18/10/2026 às 11h43 (checksum conferido). Importa somente layout e posições dos NPCs: não injeta progresso, tarefas, scripts ou relógio do backup. Conserva a migração da sala e o gesto de toque da v51. Quando não existe rascunho local, recarregar usa esse padrão. Rascunhos existentes continuam prioritários; o botão Restaurar último layout enviado permite recuperação explícita.

Restaurar último layout enviado agora guarda primeiro o cenário atual em hc-layout-before-reset-v1 e recupera HC_LAYOUT_PADRAO, em vez da geometria bruta. Se a cópia falhar, cancela o reset. Desfazer restauração recupera a cópia, inclusive após recarregar a página. Um reset realizado antes desta versão não tinha essa cópia preventiva.

Ajuste final v53: removida a opção de voltar à planta bruta/original. O único comando de restauração leva ao último layout enviado, com a confirmação e a cópia para desfazer.

## Recuperação direta — v54

Teste ampliado para usar todas as malhas reais do catálogo, os dois andares e cada transformação do backup: 483 poses restauradas, inclusive após reset e em restaurações sucessivas. Sem acesso ao rascunho do celular; causa específica no aparelho não confirmada.

Link explícito de recuperação usa recuperar-cenario=david-20261018-1143. Ao abrir esse link, a inicialização escolhe diretamente o último layout enviado, sem importar antes o rascunho local; a restauração grava o layout recuperado e retira o parâmetro da URL. Guarda também o texto do rascunho anterior em hc-draft-before-recovery-v54. Aviso visível informa sucesso e versão 54. Restauração transacional com tentativa de rollback em falhas.

Corrigida a montagem do botão Desfazer restauração: o evento existia, mas faltava criar o botão no HTML inicial do editor. Teste DOM agora verifica sua presença na aba Layout. Testes de recuperação usam o importador e catálogo reais, com rascunho incorreto e JSON malformado. Sem validação em aparelho físico.

## v57 — Cotas de paredes e portas em tempo real

Selecionar uma parede mostra automaticamente o comprimento, a espessura e os vãos alinhados adjacentes no cenário. As cotas acompanham o arraste e as medidas aplicadas, sem depender de passar o mouse: funciona também por seleção no celular. Azul identifica o comprimento da parede; verde identifica a abertura livre entre faces. A medida não desconta o batente.

A opção “Mostrar todos os vãos (m)” está disponível junto aos campos de medidas em Objetos e também em Layout; os dois controles permanecem sincronizados. Desmarcá-la mantém as medidas da parede selecionada. Sair da edição oculta as cotas. Móveis não são usados como paredes na medição.

Testes verificam vãos horizontais e verticais, alteração de 0,80 para 0,90 m ao editar a parede, exclusão de emendas e paredes desalinhadas, layout dos dois andares, montagem do painel, visibilidade e ausência de bloqueio dos eventos de toque/mouse. Limitação: sem conferência visual no celular nesta sessão.
