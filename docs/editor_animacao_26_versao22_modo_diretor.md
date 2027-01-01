# Versão 22: modo diretor no editor instalado (29/12/2026)

David perguntou por que havia outro app e pediu para juntar ("Pode passar"). O modo diretor, que estava só na página de teste, passou para o editor oficial.

- O editor abre no **modo diretor**: escolher a pessoa e o movimento, ver o aviso do que está estranho, mandar arrumar, clicar no corpo ou pedir por escrito.
- **Ajuste fino** abre a tela de antes, com todas as ferramentas; "Voltar ao modo diretor" volta.
- **Gostei, pode ir para o jogo** salva, aprova e marca em "Mandar para o jogo", quando aquele personagem tem lugar para o movimento. Sentar e Levantar só têm lugar na Helena: nos outros fica aprovado (campo `aprovado`), para tratar na 1.7.1.
- Levados da página de teste: Caio (Sentar, Levantar, Teclar) e Bianca (Sentar). O resto do banco ficou igual.
- Novos no menu do Caio: máquina e pegar. Objeto novo: cadeira.
- Gerar de novo: `parte9/v22_diretor.py parte9/base_v21_index.html <saída> oficial` (sem `oficial`, sai a página de teste).
- Backup da v21 e do banco: `14_backups/2026-12-29/`.
- A cópia sem internet (`offline.html`, aberta pelo `.bat`) continua na versão antiga.

## Versão 23: mão no colo (29/12/2026, à noite)

O David não conseguia arrumar o braço do Marcos ao sentar: a mão ficava no ar e o editor dizia "Nada estranho por aqui". Combinado: **o Claude arruma e mostra; o David diz "gostei" ou o que incomoda.**

- O editor agora avisa "A mão direita fica no ar quando Marcos está sentado" (sentar e levantar, sem mesa). Movimento aprovado não recebe esse aviso.
- "Arrumar" abre os dedos, deita a palma na coxa e acompanha a perna enquanto a pessoa está sentada (`dirColo` em `diretor.js`).
- Testado em cópia: sentar ficou sem aviso em Marcos, Camila, Eduardo, Sérgio, Tereza, Lúcia, Patrícia e Renata. Diego: 3 cm na cadeira. Sr. Arnaldo e Roberto ainda afundam 6 cm.
- Levantar: Marcos, Diego, Caio e Roberto ainda precisam de acerto.
- Marcos sentar: o David refez e aprovou uma versão às 00:56 UTC de 30/12, enquanto a minha ficava pronta. A minha NÃO foi gravada; está em `14_backups/2026-12-29/para_gravar_v22/marcos_sentar_arrumado.json`, esperando a escolha dele (imagem 41).

## Versão 24 e o sentar de todos (31/12/2026)

- O David escolheu a **versão B** do Marcos (mãos na perna) e disse que não precisa ficar perfeito: 90% está bom.
- Gravado o sentar de 11 personagens no banco: Marcos (B, aprovado) e, esperando o "gostei" do David, Camila, Diego, Sr. Arnaldo, Sérgio, Roberto, Eduardo, Patrícia, Tereza, Renata e Lúcia. Caio, Helena e Bianca não foram tocados. Imagem 42.
- A versão B do Marcos já tinha sido gravada em 29/12, mas uma página aberta com a versão antiga regravou por cima ao salvar o xerox. **Depois de gravar pelo banco, pedir para o David fechar e abrir o editor.**
- O editor agora: move a pessoa larga para a frente na cadeira, apoia as duas mãos juntas e abre os quatro dedos do Roberto.
- Sobras: Roberto encosta a perna 3 cm na cadeira aos 1,3 s; o pé da Patrícia dá um pulinho de 6 cm aos 1,5 s.
- Backup do banco (antes e depois) e da v23: `14_backups/2026-12-31/`.

### Arquivo e celular para todos (31/12/2026, 14h45)

- Pedido do David: o "procurando arquivo" da Renata e o celular do Marcos valem para todos que usam esses movimentos no jogo. Imagem 43.
- **Arquivo** (vaga `procurar`): Helena, Marcos, Caio, Diego, Roberto, Sérgio, Patrícia, Lúcia e Tereza usam `renata~using_a_filing_cabinet`, com a pasta na mão a partir de 7,13 s. A versão própria aprovada da Helena continua guardada. A Bianca usa outro movimento (`searching_files_high`), aprovado por ele, e ficou como está.
- **Celular** (vaga `celular_pe`): mesmo aparelho e encaixe do Marcos. Helena e Lourdes usam o movimento dele; os outros, a própria gravação. A mão acompanha a orelha de 4 a 34 s.
- **Para a 1.7.1:** o movimento da Renata dura 11,47 s (os antigos, 10,33 s). Conferir a cena da gaveta, que abre aos 9,2 s, e a pasta na mão, que o jogo precisa mostrar de 7,13 s em diante.
- Script: `espalha.py` (rascunho); documentos gravados em `14_backups/2026-12-31/para_gravar_arquivo/`.

### Levantar da cadeira (31/12/2026)

- Gravado o `sit_to_stand` de 14 personagens (todos menos a Lourdes, que não tem esse movimento). Falta o "gostei" do David. Imagem 44.
- O Caio tinha um levantar editado e não aprovado, com a mão no ar: foi refeito do zero. A versão antiga está em `animacoes_antes_do_levantar.jsonl`.
- Roberto: altura acertada à mão (o arrumar automático deixava 6 cm dentro da cadeira). Tereza: tiradas marcas velhas do braço que davam tranco.
- Sobra: braço direito do Caio encosta 5 cm no próprio corpo aos 0,9 s.
- **Para a 1.7.1:** vagas `sit` e `rise` ainda não marcadas em `jogo`; marcar depois do "gostei".
- Documentos gravados em `14_backups/2026-12-31/para_gravar_levantar/`.
