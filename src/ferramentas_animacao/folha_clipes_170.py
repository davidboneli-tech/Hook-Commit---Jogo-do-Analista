"""Folha de contato dos clipes prontos do jogador (pontos do corpo, vista 3/4). uso: python folha_clipes_170.py S saida.png player clipe [clipe ...]"""
import numpy as np, json, sys, gzip, os
from PIL import Image, ImageDraw
S, out, P = sys.argv[1:4]; L = sys.argv[4:]; N, W, H = 12, 110, 190
V = json.load(open(f'{S}/game_{P}/model.json', encoding='utf-8'))['vertices']; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v170', 'anim_jogador', P)
A = np.full((len(L) * H, N * W + 90, 3), 255, np.uint8); T = []
for r, k in enumerate(L):
    c = json.load(open(f'{D}/{k}.json')); q = np.frombuffer(gzip.decompress(open(f'{D}/{k}.bin.gz', 'rb').read()), '<i2').astype(np.int32).reshape(c['count'], V * 3); b = (np.cumsum(q, 0) * c['step']).reshape(-1, V, 3); T.append((2, r * H + 5, f"{k}\n{c['duration']}s"))
    for n in range(N):
        i = int(n * (c['count'] - 1) / (N - 1)); x, y, z = b[i].T; a = .9; X = x * np.cos(a) - z * np.sin(a); Z = x * np.sin(a) + z * np.cos(a); o = np.argsort(Z)
        px = (90 + n * W + 55 + X * 88).astype(int)[o]; py = ((r + 1) * H - 12 - y * 88).astype(int)[o]; g = np.clip((Z[o] - Z.min()) / (np.ptp(Z) + 1e-6) * 170 + 40, 0, 255).astype(int)
        m = (px > 0) & (px < A.shape[1] - 1) & (py > 0) & (py < A.shape[0] - 1)
        for dx in (0, 1):
            for dy in (0, 1): A[py[m] + dy, px[m] + dx] = np.stack([220 - g[m], 200 - g[m] // 2, 255 - g[m] // 3], 1)
        T.append((94 + n * W, r * H + 4, '%.1f' % (i / c['fps'])))
im = Image.fromarray(A); d = ImageDraw.Draw(im)
for x, y, t in T: d.text((x, y), t, fill='black')
im.save(out)
