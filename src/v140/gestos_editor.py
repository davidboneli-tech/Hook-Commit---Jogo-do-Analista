"""1.4.0 · os três gestos novos (anim_gestos/) também no editor de cenário publicado (aba Vida).
O editor guarda cada arquivo de NPC em dados/npc/<chave>.js (__hcA("chave","base64")) e o mapa em dados/js/emb_game_npc_models_mjs.js.
uso: python gestos_editor.py pasta_dados_atual pasta_saida
  pasta_dados_atual = a pasta dados/ de uma montagem igual à publicada (conferir sha256 com list_files)
  pasta_saida recebe só os arquivos novos ou trocados, com o mesmo caminho (dados/...), para publicar com publish_files."""
import os, re, sys, json, base64, hashlib, gzip

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, os.environ.get('HC_PASTA', 'anim_gestos'))   # HC_PASTA=anim_sofa para o sentar/levantar do sofá
src, out = sys.argv[1:3]
MODF = os.path.join('js', 'emb_game_npc_models_mjs.js')
mods = open(os.path.join(src, MODF), encoding='utf-8').read()


def grava(rel, txt):
    p = os.path.join(out, 'dados', rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='ascii' if rel.startswith('npc') else 'utf-8', newline='').write(txt)


feitos = []
for p in sorted(os.listdir(PASTA)):
    d = os.path.join(PASTA, p)
    if not os.path.isdir(d): continue
    clips = sorted(f[:-7] for f in os.listdir(d) if f.endswith('.bin.gz'))
    km = re.search(r'"/game/npcs/' + re.escape(p) + r'/model\.json":\["application/json","([0-9a-f]+)"\]', mods)
    assert km, p
    k = km.group(1); txt = open(os.path.join(src, 'npc', k + '.js'), encoding='ascii').read()
    m = re.fullmatch(r'__hcA\("%s","([A-Za-z0-9+/=]*)"\);' % k, txt.strip()); assert m, k
    bruto = base64.b64decode(m.group(1)); gz = bruto[:2] == bytes((31, 139))
    meta = json.loads((gzip.decompress(bruto) if gz else bruto).decode('utf-8'))
    extra = ''
    for c in clips:
        assert '"/game/npcs/%s/%s.bin.gz"' % (p, c) not in mods, p + ' já tem ' + c
        meta['clips'][c] = json.load(open(os.path.join(d, c + '.json'), encoding='utf-8'))
        raw = open(os.path.join(d, c + '.bin.gz'), 'rb').read()
        kc = hashlib.sha1((c + '|' + p).encode() + raw).hexdigest()[:16]
        assert not os.path.exists(os.path.join(src, 'npc', kc + '.js'))
        grava(os.path.join('npc', kc + '.js'), '__hcA("%s","%s");' % (kc, base64.b64encode(raw).decode()))
        extra += ',"/game/npcs/%s/%s.bin.gz":["application/octet-stream","%s"]' % (p, c, kc)
    novo = json.dumps(meta, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    grava(os.path.join('npc', k + '.js'), '__hcA("%s","%s");' % (k, base64.b64encode(gzip.compress(novo, 9) if gz else novo).decode()))
    mods = mods.replace(km.group(0), km.group(0) + extra, 1)
    feitos.append(p)
grava(MODF, mods)
print('editor: gestos de', len(feitos), 'NPCs:', ' '.join(feitos))
