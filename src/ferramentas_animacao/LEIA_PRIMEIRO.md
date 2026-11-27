# Ferramentas de conversão de animação (Mixamo → jogo)

Criadas em 24/11/2026 para a build 1.1.1. Usam o Blender 5.2 instalado (C:\Program Files\Blender Foundation\Blender 5.2) e o Python dele (já vem com numpy).

Ordem:
1. `inspect.py` + `mods.py`: abrem o HTML da build e extraem o código e os módulos embutidos.
2. `getclip.py`: extrai `model.json` e os clipes atuais de um NPC.
3. `uvdump.py` (dentro do Blender) + `uvmatch.py`: ligam os vértices do FBX aos do jogo pelo UV (o casamento tem que ser 100%).
4. `bake.py` (dentro do Blender): grava a posição dos vértices quadro a quadro (30 fps).
5. `convert.py`: escala, posição, trecho que fecha o laço, distância do passo, cabeça e mãos. Grava `.bin.gz` e `model.json` no formato do jogo.
6. `assemble.py`: troca os blocos de dados no HTML e gera a build nova.
7. `verify.py`: confere se os clipes da build nova abrem e têm o tamanho certo.

Os caminhos ficam no topo de cada comando. Siga a regra de versionamento (01_documentacao/regra_de_versionamento.md).
