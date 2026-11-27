# Regra de versionamento — Hook & Commit

Definida por David em 24/11/2026. Vale para toda build do jogo daqui em diante. É uma regra fixa: não se cria exceção sem a aprovação de David.

## 1. Formato

`X.Y.Z`, só números e sem sufixo.

- Arquivo da build: `hook_commit_X.Y.Z.html`
- Pasta da build: `hook_commit_X.Y.Z`
- **Proibido:** `-dev`, `-backend`, `-beta`, `-rc`, `+build`, `_final`, `_v2`, `_novo`, `(1)`, datas ou qualquer outro complemento no nome.

## 2. Qual número sobe

| Número | Quando sobe | Exemplos |
|---|---|---|
| **Z** (correção) | Corrigir bug, ajustar animação ou posição, mudar texto, mudar desempenho, trocar o layout padrão, revisar o catálogo | 1.1.0 → 1.1.1 |
| **Y** (conteúdo) | Criar capítulo, cena, personagem, mecânica, tela ou rotina nova. Mudar o formato do save (com conversão do save antigo) | 1.1.4 → 1.2.0 |
| **X** (grande) | Só com decisão explícita de David: reformulação total, ou save antigo que não pode ser convertido | 1.4.2 → 2.0.0 |

- Quando Y sobe, Z volta a 0. Quando X sobe, Y e Z voltam a 0.
- Se uma entrega tem correção e conteúdo novo, vale o número maior: sobe Y.
- Em caso de dúvida entre Z e Y, perguntar a David antes de gerar a build.

## 3. Entregas

1. Toda build enviada a David para teste recebe um número **novo**.
2. Um número nunca é reaproveitado. Um arquivo nunca é sobrescrito.
3. Uma entrega gera **uma** build. Não se mandam variantes paralelas (A/B, "opção 1/2") com nomes diferentes. Se houver alternativas, elas ficam dentro da mesma build ou se pergunta antes.
4. Build reprovada vai para o histórico com o mesmo nome e não é renumerada. A correção sai no número seguinte.
5. Cada build entra com uma linha em `historico_de_versoes.md`: número, data, o que mudou e se foi aprovada.

## 4. Saves

- As chaves de save no navegador (`hc-...-v1`) só mudam quando o formato do save muda. Nesse caso sobe Y e a build converte o save antigo.
- Uma build que não converte o save antigo só sai como X, com aprovação de David.

## 5. Ponto de partida

- A antiga `hook_commit_1.1.0-dev-backend84` passa a ser **1.1.0**.
- As builds anteriores (v56…v68, backend1…backend83) ficam no histórico com os nomes originais e não são renomeadas.
- A 1.0.0 é considerada já lançada. Por isso não se usa a faixa 0.Y.Z.
- A documentação do Drive que cita "backend" ou "-dev" será atualizada numa etapa separada.

## Publicação no site (aprovado pelo David em 25/11/2026)

- A partir da 1.2.2 a build vem dividida: `hook_commit_X.Y.Z/hc_teste/hook_commit_X.Y.Z.html` + a pasta `dados/` ao lado (o html não abre sem ela).
- Para publicar no itch.io vai junto `hook_commit_X.Y.Z.zip`: o mesmo jogo, com o html renomeado para `index.html` dentro do zip, porque o site exige esse nome. Não é variante: é o mesmo número e o mesmo conteúdo.
