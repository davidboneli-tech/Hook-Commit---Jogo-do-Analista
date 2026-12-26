"""1.7.0 · o fim da xerox do jogador volta ao parado dentro do próprio clipe (últimos 0,7 s), para o braço não pular. Roda uma vez por clipe (marca "fim":1).
uso: python fim_suave_170.py S player [...]"""
import numpy as np, gzip, json, sys, os
S = sys.argv[1]; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v170', 'anim_jogador')
for p in sys.argv[2:]:
    j = f'{A}/{p}/xerox.json'; c = json.load(open(j))
    if c.get('fim'): print(p, 'já feito'); continue
    m = json.load(open(f'{S}/game_{p}/model.json', encoding='utf-8')); V = m['vertices'] * 3; ci = m['clips']['idle']
    le = lambda f, k: np.cumsum(np.frombuffer(gzip.decompress(open(f, 'rb').read()), '<i2').astype(np.int32).reshape(k['count'], V), 0)
    q = le(f'{A}/{p}/xerox.bin.gz', c).astype(float); i0 = le(f'{S}/game_{p}/idle.bin.gz', ci)[0] * ci['step'] / c['step']; n = c['count']
    for k in range(8):
        w = (k + 1) / 8; w = w * w * (3 - 2 * w); f = n - 8 + k; q[f] = q[f] * (1 - w) + i0 * w
        for t in ('heads', 'hands'):
            for e in range(3): c[t][f * 3 + e] = round(c[t][f * 3 + e] * (1 - w) + ci[t][e] * w, 5)
    q = np.round(q).astype(np.int32); d = q.copy(); d[1:] -= q[:-1]; assert np.abs(d).max() < 32767
    open(f'{A}/{p}/xerox.bin.gz', 'wb').write(gzip.compress(d.astype('<i2').tobytes(), 9)); c['fim'] = 1; json.dump(c, open(j, 'w')); print(p, 'ok', round(np.abs(np.diff(q, axis=0)).max() * c['step'] * 100, 1), 'cm')
