"""Sentar e levantar do sofá com a animação de verdade (Mixamo Stand To Sit / Sit To Stand). 05/12/2026, David: "essa animação de sentar no sofá tá feia".
Antes o motor misturava a pose de pé (idle) com a sentada (typing) por 1,5 s e o corpo "derretia" de uma para outra.
Aqui o clipe começa encaixado numa pose do jogo e termina encaixado na outra, para não dar pulo:
  sit  : começa no idle (de pé)  e termina no drink (sentado com o copo, que é a pose do sofá)
  rise : começa no drink         e termina no idle
O deslocamento para trás (até o assento) continua por conta do motor (anchor de L para L.seat), como antes;
por isso a posição do corpo no clipe vai do encaixe inicial ao final com uma curva suave, e nos 0,4 s das pontas a forma
do corpo se aproxima da pose do jogo (mãos no copo).
uso: python convert_sit.py S personagem clipe(sit|rise) escala
  S/game_<personagem>/model.json, idle.bin.gz, drink.bin.gz ; S/uvmap_<personagem>_0.npy ; S/bk/<personagem>_<clipe>.bin(.json)
saída: S/out_<personagem>/<clipe>.bin.gz + <clipe>.json + relatorio_<clipe>.json"""
import numpy as np, gzip, json, sys, os
S, P, CLIP, ESC = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
gdir = f'{S}/game_{P}'; odir = f'{S}/out_{P}'; os.makedirs(odir, exist_ok=True)
meta = json.load(open(f'{gdir}/model.json', encoding='utf-8')); V = meta['vertices']
vmap = np.load(f'{S}/uvmap_{P}_0.npy')
SRC, FPS, STEP, PONTA = 30.0, 10, 0.002, 0.4


def quadro0(nome):
    c = meta['clips'][nome]
    q = np.frombuffer(gzip.decompress(open(f'{gdir}/{c["file"]}', 'rb').read()), dtype='<i2').astype(np.int32).reshape(c['count'], V * 3)
    return (np.cumsum(q, 0) * c['step']).reshape(c['count'], V, 3)[0]


idle, drink = quadro0('idle'), quadro0('drink')
A, B = (idle, drink) if CLIP == 'sit' else (drink, idle)
info = json.load(open(f'{S}/bk/{P}_{CLIP}.bin.json'))
b = np.fromfile(f'{S}/bk/{P}_{CLIP}.bin', dtype='<f4').reshape(info['count'], -1, 3)[:, vmap].astype(np.float64) * ESC
n = len(b); T = (n - 1) / SRC
count = int(np.floor(T * FPS + 1e-6)) + 1
tt = np.arange(count) / FPS
fr = tt * SRC; a = np.clip(np.floor(fr).astype(int), 0, n - 1); a2 = np.clip(a + 1, 0, n - 1); w = (fr - a)[:, None, None]
f = b[a] * (1 - w) + b[a2] * w
offA = np.median(A - f[0], axis=0); offB = np.median(B - f[-1], axis=0)
x = tt / tt[-1]; s = (x * x * (3 - 2 * x))[:, None, None]
f = f + offA + (offB - offA) * s
# pontas: a forma do corpo encosta na pose do jogo (sem pulo ao trocar de clipe)
for k in range(count):
    wa = max(0.0, 1 - tt[k] / PONTA); wb = max(0.0, 1 - (tt[-1] - tt[k]) / PONTA)
    wa, wb = wa * wa * (3 - 2 * wa), wb * wb * (3 - 2 * wb)
    f[k] = f[k] * (1 - wa - wb) + A * wa + B * wb if wa + wb <= 1 else (A if wa >= wb else B)
qq = np.round(f / STEP).astype(np.int32).reshape(count, V * 3)
d = qq.copy(); d[1:] -= qq[:-1]
assert np.abs(d).max() < 32767
raw = gzip.compress(d.astype('<i2').tobytes(), 9)
open(f'{odir}/{CLIP}.bin.gz', 'wb').write(raw)
nc = dict(file=f'{CLIP}.bin.gz', fps=FPS, count=count, duration=round(float(T), 4), step=STEP, encoding='delta', distance=0)
ci = meta['clips']['idle']   # cabeça e mão (o jogo usa para o olhar, o balão e o objeto na mão): mesma conta do convert_novo.py
for k in ('heads', 'hands'):
    if k in ci:
        p = np.array(ci[k][:3]); idx = np.argsort(np.linalg.norm(idle - p, axis=1))[:12]
        dd = p - idle[idx].mean(0)
        nc[k] = [round(float(x), 5) for x in (f[:, idx].mean(1) + dd).reshape(-1)]
json.dump(nc, open(f'{odir}/{CLIP}.json', 'w', encoding='utf-8'))
rel = dict(quadros=count, duracao=round(float(T), 2), kb=round(len(raw) / 1024),
           encaixe_inicio_mm=round(float(np.linalg.norm(A - f[0], axis=1).mean() * 1000), 1),
           encaixe_fim_mm=round(float(np.linalg.norm(B - f[-1], axis=1).mean() * 1000), 1),
           maior_salto_mm=round(float(np.abs(np.diff(f, axis=0)).max() * 1000), 1))
json.dump(rel, open(f'{odir}/relatorio_{CLIP}.json', 'w'), indent=1)
print(P, CLIP, rel)
