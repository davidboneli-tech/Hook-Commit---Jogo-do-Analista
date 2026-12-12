"""Grava alguns segundos da aba (screencast do Chrome) e salva os quadros em JPG numa pasta.
uso: python gravar.py PASTA SEGUNDOS [--match X] [--port 9340] [--recorte x0,y0,x1,y1]
Depois: python gravar.py --gif PASTA_A PASTA_B saida.gif  (lado a lado: A à esquerda, B à direita, com legenda)"""
import sys, os, json, base64, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')


def gravar(pasta, seg):
    import cdp
    os.makedirs(pasta, exist_ok=True)
    ws = cdp.aba(); ws.s.settimeout(5)
    ws.n += 1; ws.send({'id': ws.n, 'method': 'Page.startScreencast', 'params': {'format': 'jpeg', 'quality': 85, 'everyNthFrame': 1}})
    t0 = time.time(); n = 0; tempos = []
    while time.time() - t0 < seg:
        try: o = json.loads(ws.recv())
        except Exception: continue
        if o.get('method') == 'Page.screencastFrame':
            p = o['params']; n += 1
            open(os.path.join(pasta, '%04d.jpg' % n), 'wb').write(base64.b64decode(p['data']))
            tempos.append(p['metadata'].get('timestamp', time.time()))
            ws.n += 1; ws.send({'id': ws.n, 'method': 'Page.screencastFrameAck', 'params': {'sessionId': p['sessionId']}})
    ws.n += 1; ws.send({'id': ws.n, 'method': 'Page.stopScreencast'})
    json.dump(tempos, open(os.path.join(pasta, 'tempos.json'), 'w'))
    print('quadros', n, 'em', seg, 's')


def gif(a, b, saida, recorte=None, rotulos=('Todos os quadros (como hoje)', 'Metade dos quadros')):
    from PIL import Image, ImageDraw, ImageFont
    def ler(p):
        fs = sorted(f for f in os.listdir(p) if f.endswith('.jpg'))
        ts = json.load(open(os.path.join(p, 'tempos.json')))
        return [os.path.join(p, f) for f in fs], ts
    fa, ta = ler(a); fb, tb = ler(b)
    dur = min(ta[-1] - ta[0], tb[-1] - tb[0]); passo = 1 / 20
    def em(fs, ts, t):
        k = 0
        while k + 1 < len(ts) and ts[k + 1] - ts[0] <= t: k += 1
        return fs[k]
    try: fonte = ImageFont.truetype('arial.ttf', 22)
    except Exception: fonte = ImageFont.load_default()
    out = []; t = 0
    while t < dur:
        ia, ib = Image.open(em(fa, ta, t)), Image.open(em(fb, tb, t))
        if recorte: ia, ib = ia.crop(recorte), ib.crop(recorte)
        W, H = ia.size
        c = Image.new('RGB', (W * 2 + 12, H + 40), (24, 28, 40)); c.paste(ia, (0, 40)); c.paste(ib, (W + 12, 40))
        d = ImageDraw.Draw(c); d.text((10, 8), rotulos[0], fill=(255, 255, 255), font=fonte); d.text((W + 22, 8), rotulos[1], fill=(255, 210, 80), font=fonte)
        out.append(c.convert('P', palette=Image.ADAPTIVE)); t += passo
    out[0].save(saida, save_all=True, append_images=out[1:], duration=int(passo * 1000), loop=0, optimize=True)
    print('gif', saida, len(out), 'quadros')


if __name__ == '__main__':
    if sys.argv[1] == '--gif':
        rec = None
        if '--recorte' in sys.argv: i = sys.argv.index('--recorte'); rec = tuple(int(x) for x in sys.argv[i + 1].split(',')); del sys.argv[i:i + 2]
        gif(sys.argv[2], sys.argv[3], sys.argv[4], rec)
    else:
        gravar(sys.argv[1], float(sys.argv[2]))
