"""1.4.0 · animação "procurar" dos seis players júnior (Mixamo "Looking Through Files Low", 14,4 s), 04/12/2026.
Os players não tinham esse clipe. Para cada um em anim_player/<player>/ (procurar.bin.gz + procurar.json, feitos com
ferramentas_animacao/convert_novo.py):
 1. cria um bloco de dados novo com o procurar.bin.gz;
 2. põe "/game/npcs/<player>/procurar.bin.gz" no mapa de arquivos do módulo game/npc-models.mjs;
 3. acrescenta clips.procurar no model.json do player que já está na build (o resto do model.json não muda).
O clipe carrega sob demanda (actor.carregar('procurar')), como o procurar dos NPCs.
uso como módulo, antes do editor_dados: h = player_procurar_140.aplicar(h)"""
import os, re, json, base64, hashlib

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, 'anim_player')
MOD = '"game/npc-models.mjs":"data:text/javascript;base64,'


def _bloco(h, k):
    tag = 'id="hcd-' + k + '">'
    a = h.index(tag) + len(tag)
    return a, h.index('</script>', a)


def aplicar(h):
    i = h.index(MOD) + len(MOD); j = h.index('"', i)
    mods = base64.b64decode(h[i:j]).decode('utf-8')
    assert '/procurar.bin.gz":["application/octet-stream"' in mods
    novos = []   # blocos de dados novos (entram antes do primeiro bloco hcd- da página)
    feitos = []
    for p in sorted(os.listdir(PASTA)):
        d = os.path.join(PASTA, p)
        if not os.path.isfile(os.path.join(d, 'procurar.bin.gz')):
            continue
        assert '"/game/npcs/%s/procurar.bin.gz"' % p not in mods, p + ' já tem o procurar'
        km = re.search(r'"/game/npcs/' + re.escape(p) + r'/model\.json":\["application/json","([0-9a-f]+)"\]', mods)
        assert km, 'model.json não achado: ' + p
        a, b = _bloco(h, km.group(1))
        meta = json.loads(base64.b64decode(h[a:b]).decode('utf-8'))
        meta['clips']['procurar'] = json.load(open(os.path.join(d, 'procurar.json'), encoding='utf-8'))
        assert meta['clips']['procurar']['file'] == 'procurar.bin.gz'
        h = h[:a] + base64.b64encode(json.dumps(meta, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode() + h[b:]
        raw = open(os.path.join(d, 'procurar.bin.gz'), 'rb').read()
        k = hashlib.sha1(b'procurar|' + p.encode() + raw).hexdigest()[:16]
        assert ('id="hcd-' + k + '"') not in h
        novos.append('<script type="application/octet-stream" id="hcd-%s">%s</script>' % (k, base64.b64encode(raw).decode()))
        ent = km.group(0)
        mods = mods.replace(ent, ent + ',"/game/npcs/%s/procurar.bin.gz":["application/octet-stream","%s"]' % (p, k), 1)
        feitos.append(p)
    assert feitos, 'nenhum clipe em anim_player'
    i = h.index(MOD) + len(MOD); j = h.index('"', i)
    h = h[:i] + base64.b64encode(mods.encode('utf-8')).decode() + h[j:]
    k0 = h.index('<script type="application/octet-stream" id="hcd-')
    h = h[:k0] + ''.join(novos) + h[k0:]
    print('procurar dos players:', ', '.join(feitos))
    return h
