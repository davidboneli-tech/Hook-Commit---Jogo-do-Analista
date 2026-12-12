"""1.4.1: transforma a cópia completa baixada no editor (botão ⬇ .json) na pasta de dados que o editor_dados.py lê.
uso: python copia_para_dados.py editor_hook_commit_completo_AAAA-MM-DD.json pasta_saida [pasta_anterior]
  layout.json  <- cenario          vida.json   <- vida          extras.json <- objetos
  maos.json    <- equipe           sons.json   <- sons da pasta anterior + os enviados ('m:id', partes juntadas)
  glb.json     <- glb_140.montar (procura os .glb pelo nome) ou cópia da pasta anterior se a lista não mudou"""
import json, os, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v140'))

src, dst = sys.argv[1:3]
ant = sys.argv[3] if len(sys.argv) > 3 else None
o = json.load(open(src, encoding='utf-8'))
assert o.get('tipo') == 'hook_commit_editor', 'não é a cópia completa do editor'
os.makedirs(dst, exist_ok=True)


def grava(nome, dado):
    json.dump(dado, open(os.path.join(dst, nome), 'w', encoding='utf-8'), ensure_ascii=False)
    print(nome, os.path.getsize(os.path.join(dst, nome)))


grava('layout.json', o['cenario'])
assert o.get('vida'), 'a cópia veio sem a aba Vida'
grava('vida.json', o['vida'])
grava('extras.json', o.get('objetos') or {})
if o.get('equipe'):
    grava('maos.json', o['equipe'])
elif ant:
    shutil.copy(os.path.join(ant, 'maos.json'), dst); print('maos.json (da pasta anterior)')
sons = json.load(open(os.path.join(ant, 'sons.json'), encoding='utf-8')) if ant else {}
for i, partes in (o.get('sonsdados') or {}).items():
    sons['m:' + i] = ''.join(partes)
grava('sons.json', sons)
glb_novo = [g.get('id') for g in (o.get('objetos') or {}).get('glb', [])]
glb_ant = [g.get('id') for g in json.load(open(os.path.join(ant, 'extras.json'), encoding='utf-8')).get('glb', [])] if ant else None
if ant and glb_novo == glb_ant and os.path.exists(os.path.join(ant, 'glb.json')):
    shutil.copy(os.path.join(ant, 'glb.json'), dst); print('glb.json (mesma lista da pasta anterior)')
else:
    import glb_140
    glb_140.montar(dst)
json.dump({'salvo_no_editor': o.get('quando'), 'origem': os.path.basename(src)}, open(os.path.join(dst, 'LEIA_ME.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', dst)
