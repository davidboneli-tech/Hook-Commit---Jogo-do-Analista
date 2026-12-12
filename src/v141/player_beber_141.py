"""1.4.1 · item 10 do teste da 1.4.0: animação "drink_pe" (beber em pé, Mixamo Drinking) dos players, 06/12/2026.
Os players só tinham o 'drink' sentado. Para cada um em anim_beber/<player>/ (drink_pe.bin.gz + drink_pe.json, feitos com
ferramentas_animacao/orq_beber_141.py), do mesmo jeito do v140/player_procurar_140.py:
 1. cria um bloco de dados novo com o drink_pe.bin.gz;
 2. põe "/game/npcs/<player>/drink_pe.bin.gz" no mapa de arquivos do módulo game/npc-models.mjs;
 3. acrescenta clips.drink_pe no model.json do player que já está na build (o resto não muda).
O clipe carrega sob demanda (actor.carregar('drink_pe')). O copo vai na mão esquerda (trilha maoE).
uso como módulo (build lida como latin-1, hcmod.BRUTO): h = player_beber_141.aplicar(h)"""
import os, re, json, base64, hashlib

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, 'anim_beber')
CLIP = 'drink_pe'
MOD = '"game/npc-models.mjs":"data:text/javascript;base64,'


def _bloco(h, k):
    tag = 'id="hcd-' + k + '">'
    a = h.index(tag) + len(tag)
    return a, h.index('</script>', a)


def aplicar(h):
    i = h.index(MOD) + len(MOD); j = h.index('"', i)
    mods = base64.b64decode(h[i:j]).decode('utf-8')
    novos, feitos = [], []
    for p in sorted(os.listdir(PASTA)):
        d = os.path.join(PASTA, p)
        if not os.path.isfile(os.path.join(d, CLIP + '.bin.gz')):
            continue
        assert '"/game/npcs/%s/%s.bin.gz"' % (p, CLIP) not in mods, p + ' já tem o ' + CLIP
        km = re.search(r'"/game/npcs/' + re.escape(p) + r'/model\.json":\["application/json","([0-9a-f]+)"\]', mods)
        assert km, 'model.json não achado: ' + p
        a, b = _bloco(h, km.group(1))
        meta = json.loads(base64.b64decode(h[a:b]).decode('utf-8'))
        assert CLIP not in meta['clips'], p
        c = json.load(open(os.path.join(d, CLIP + '.json'), encoding='utf-8'))
        assert c['file'] == CLIP + '.bin.gz' and c.get('maoE'), p
        meta['clips'][CLIP] = c
        h = h[:a] + base64.b64encode(json.dumps(meta, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode() + h[b:]
        raw = open(os.path.join(d, CLIP + '.bin.gz'), 'rb').read()
        k = hashlib.sha1((CLIP + '|').encode() + p.encode() + raw).hexdigest()[:16]
        assert ('id="hcd-' + k + '"') not in h
        novos.append('<script type="application/octet-stream" id="hcd-%s">%s</script>' % (k, base64.b64encode(raw).decode()))
        ent = km.group(0)
        mods = mods.replace(ent, ent + ',"/game/npcs/%s/%s.bin.gz":["application/octet-stream","%s"]' % (p, CLIP, k), 1)
        feitos.append(p)
    assert feitos, 'nenhum clipe em anim_beber'
    i = h.index(MOD) + len(MOD); j = h.index('"', i)
    h = h[:i] + base64.b64encode(mods.encode('utf-8')).decode() + h[j:]
    k0 = h.index('<script type="application/octet-stream" id="hcd-')
    h = h[:k0] + ''.join(novos) + h[k0:]
    print(CLIP + ' dos players:', len(feitos), ', '.join(feitos))
    return h
