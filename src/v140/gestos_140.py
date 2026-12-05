"""1.4.0 · três gestos novos dos NPCs (David, 05/12/2026): concordar, feliz (gesto feliz com a mão) e olhar (olhar para o lado).
Feitos com ferramentas_animacao/orq_gestos_140.py a partir do "Gestures Pack Basic" de cada NPC. Para cada anim_gestos/<npc>/<clipe>.bin.gz:
 1. cria um bloco de dados novo com o .bin.gz;
 2. põe "/game/npcs/<npc>/<clipe>.bin.gz" no mapa de arquivos do módulo game/npc-models.mjs;
 3. acrescenta clips.<clipe> no model.json do NPC que já está na build.
Os clipes carregam sob demanda (actor.carregar), como o procurar. Mesmo método do player_procurar_140.py.
uso como módulo, depois das animações refeitas (2c): h = gestos_140.aplicar(h)"""
import os, re, json, base64, hashlib, gzip

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, 'anim_gestos')
MOD = '"game/npc-models.mjs":"data:text/javascript;base64,'


def _bloco(h, k):
    tag = 'id="hcd-' + k + '">'
    a = h.index(tag) + len(tag)
    return a, h.index('</script>', a)


def aplicar(h, pasta='anim_gestos'):   # pasta='anim_sofa': sentar/levantar do sofá (sofa_sit, sofa_rise)
    PASTA = os.path.join(AQUI, pasta)
    if not os.path.isdir(PASTA):
        print('gestos: pasta anim_gestos não existe'); return h
    i = h.index(MOD) + len(MOD); j = h.index('"', i)
    mods = base64.b64decode(h[i:j]).decode('utf-8')
    novos, feitos = [], []
    for p in sorted(os.listdir(PASTA)):
        d = os.path.join(PASTA, p)
        if not os.path.isdir(d): continue
        clips = sorted(f[:-7] for f in os.listdir(d) if f.endswith('.bin.gz'))
        if not clips: continue
        km = re.search(r'"/game/npcs/' + re.escape(p) + r'/model\.json":\["application/json","([0-9a-f]+)"\]', mods)
        assert km, 'model.json não achado: ' + p
        a, b = _bloco(h, km.group(1))
        bruto = base64.b64decode(h[a:b]); gz = bruto[:2] == bytes((31, 139))   # o model.json pode estar comprimido
        meta = json.loads((gzip.decompress(bruto) if gz else bruto).decode('utf-8'))
        ent = km.group(0); extra = ''
        for c in clips:
            assert '"/game/npcs/%s/%s.bin.gz"' % (p, c) not in mods, p + ' já tem ' + c
            meta['clips'][c] = json.load(open(os.path.join(d, c + '.json'), encoding='utf-8'))
            assert meta['clips'][c]['file'] == c + '.bin.gz'
            raw = open(os.path.join(d, c + '.bin.gz'), 'rb').read()
            k = hashlib.sha1((c + '|' + p).encode() + raw).hexdigest()[:16]
            assert ('id="hcd-' + k + '"') not in h
            novos.append('<script type="application/octet-stream" id="hcd-%s">%s</script>' % (k, base64.b64encode(raw).decode()))
            extra += ',"/game/npcs/%s/%s.bin.gz":["application/octet-stream","%s"]' % (p, c, k)
        novo = json.dumps(meta, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
        h = h[:a] + base64.b64encode(gzip.compress(novo, 9) if gz else novo).decode() + h[b:]
        mods = mods.replace(ent, ent + extra, 1)
        feitos.append('%s(%s)' % (p, ','.join(clips)))
    i = h.index(MOD) + len(MOD); j = h.index('"', i)
    h = h[:i] + base64.b64encode(mods.encode('utf-8')).decode() + h[j:]
    if novos:
        k0 = h.index('<script type="application/octet-stream" id="hcd-')
        h = h[:k0] + ''.join(novos) + h[k0:]
    print('gestos dos NPCs:', ' '.join(feitos))
    return h
