"""Converte um bake do Blender (30 fps, vértices do FBX) no formato de clipe do jogo.
uso: python convert.py S npc tag clip1:lmin:lmax clip2:... """
import numpy as np, gzip, json, sys, os
S, npc, tag = sys.argv[1:4]
specs = [a.split(':') for a in sys.argv[4:]]
gdir = f'{S}/game_{npc}'; odir = f'{S}/out_{npc}'; os.makedirs(odir, exist_ok=True)
meta = json.load(open(f'{gdir}/model.json', encoding='utf-8')); V = meta['vertices']
vmap = np.load(f'{S}/uvmap_{tag}_0.npy')
SRC = 30.0; FPS = 10; STEP = 0.002

def old(clip):
    c = meta['clips'][clip]
    q = np.frombuffer(gzip.decompress(open(f'{gdir}/{c["file"]}', 'rb').read()), dtype='<i2').astype(np.int32).reshape(c['count'], V * 3)
    return (np.cumsum(q, 0) * c['step']).reshape(c['count'], V, 3)

def bake(clip):
    info = json.load(open(f'{S}/bk/{tag}_{clip}.bin.json'))
    b = np.fromfile(f'{S}/bk/{tag}_{clip}.bin', dtype='<f4').reshape(info['count'], -1, 3)
    return b[:, vmap].astype(np.float64)

# escala: altura do andar novo = altura do andar atual do jogo
ow, nw = old('walk'), bake('walk')
scale = np.median(ow[:, :, 1].max(1)) / np.median(nw[:, :, 1].max(1))
print('escala', round(scale, 4))
report = {}

def sample(b, t):  # b a 30 fps, t em segundos
    f = t * SRC; a = np.clip(np.floor(f).astype(int), 0, len(b) - 1); c = np.clip(a + 1, 0, len(b) - 1); w = (f - a)[:, None, None]
    return b[a] * (1 - w) + b[c] * w

def track_sets(o, c):
    out = {}
    for k in ('heads', 'hands', 'maoE'):
        if k in c:
            p = np.array(c[k][:3]); d = np.linalg.norm(o[0] - p, axis=1); idx = np.argsort(d)[:12]
            out[k] = (idx, p - o[0][idx].mean(0))
    return out

for clip, lmin, lmax in specs:
    full = lmin == 'full'
    lmin, lmax = (0.0, 0.0) if full else (float(lmin), float(lmax))
    c = meta['clips'][clip]; o = old(clip); b = bake(clip) * scale
    n = len(b); dist = None
    if full:
        # gesto que toca uma vez (sim, não): o movimento inteiro, do começo ao fim
        T = (n - 1) / SRC; t0 = 0.0; err = float(np.linalg.norm(b[0] - b[-1], axis=1).mean())
    elif clip == 'walk':
        # ciclo inteiro do Mixamo; tira o avanço (root motion) e guarda a distância por ciclo
        T = (n - 1) / SRC
        cen = b[:, :, [0, 2]].mean(1); drift = (cen[-1] - cen[0])
        dist = float(np.linalg.norm(drift))
        tt = np.arange(n)[:, None] / (n - 1)
        b[:, :, 0] -= (tt * drift[0]); b[:, :, 2] -= (tt * drift[1])
        t0 = 0.0; err = float(np.linalg.norm(b[0] - b[-1], axis=1).mean())
        if dist < 0.3:
            # andar "no lugar": a distância por ciclo = 2 passos; passo = quanto o pé apoiado desliza para trás
            pe = np.where((b[0][:, 1] < 0.06) & (b[0][:, 0] < 0))[0]
            z = b[:, pe, 2].mean(1); y = b[:, pe, 1].mean(1)
            apoio = y < np.percentile(y, 50)
            dist = float(2 * (z[apoio].max() - z[apoio].min()))
    else:
        # trecho que fecha melhor o laço (início ≈ fim), entre lmin e lmax segundos
        sub = b[:, ::15]; best = None
        for L in np.arange(lmin, lmax + 1e-6, 0.5):
            Lf = int(round(L * SRC))
            for s in range(0, n - Lf, 6):
                e = np.linalg.norm(sub[s] - sub[s + Lf], axis=1).mean()
                if best is None or e < best[0]: best = (e, s, L)
        err, s, T = best; t0 = s / SRC; err = float(err)
    count = int(np.floor(T * FPS + 1e-6)) + 1
    times = t0 + np.arange(count + 1) / FPS
    if clip == 'walk':  # laço: 1 quadro a mais, que volta ao começo do ciclo (sem pausa no fim)
        count = int(np.ceil(T * FPS - 1e-6)) + 1
        times = t0 + (np.arange(count + 1) / FPS) % T
    times = np.minimum(times, (n - 1) / SRC)
    f = sample(b, times)[:count]
    # posição: x,z pela mediana em relação ao clipe atual; pés no mesmo chão do clipe atual
    off = np.median(o[0] - f[0], axis=0); off[1] = o[0][:, 1].min() - f[0][:, 1].min()
    f = f + off
    q = np.round(f / STEP).astype(np.int32).reshape(count, V * 3)
    d = q.copy(); d[1:] -= q[:-1]
    assert np.abs(d).max() < 32767
    raw = d.astype('<i2').tobytes()
    open(f'{odir}/{c["file"]}', 'wb').write(gzip.compress(raw, 9))
    nc = {k: v for k, v in c.items() if k not in ('heads', 'hands', 'maoE')}
    nc.update(fps=FPS, count=count, duration=round(float(T), 4), step=STEP, encoding='delta')
    for k, (idx, dd) in track_sets(o, c).items():
        nc[k] = [round(float(x), 5) for x in (f[:, idx].mean(1) + dd).reshape(-1)]
    if dist is not None: nc['distance'] = dist
    meta['clips'][clip] = nc
    report[clip] = dict(inicio=round(t0, 2), duracao=round(float(T), 2), quadros=count, laco_mm=round(err * 1000, 1),
                        pos_cm=[round(x * 100, 1) for x in off], dif_atual_mm=round(float(np.linalg.norm(o[0] - f[0], axis=1).mean() * 1000), 1),
                        kb=round(len(gzip.compress(raw, 9)) / 1024), distancia=dist)
    print(clip, report[clip])
meta['source'] = meta.get('source', '') + ' · ' + os.environ.get('HC_VERSAO','1.1.1') + ' Mixamo: ' + ','.join(s[0] for s in specs)
json.dump(meta, open(f'{odir}/model.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(report, open(f'{odir}/relatorio.json', 'w'), indent=1)
