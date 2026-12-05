"""Cria um clipe NOVO (que o personagem ainda não tem) a partir de um bake do Blender. 04/12/2026, "procurar" dos players.
Diferente do convert.py, que troca um clipe que já existe e usa o clipe antigo como referência.
Aqui a referência é o clipe parado (idle): mesma altura, mesmo lugar no chão, cabeça e mãos seguidas pelos mesmos vértices.
uso: python convert_novo.py S personagem clipe [inicio_s fim_s]
  S/game_<personagem>/model.json e idle.bin.gz  (extraídos da build)
  S/uvmap_<personagem>_0.npy                    (uvmatch.py, casamento 100%)
  S/bk/<personagem>_<clipe>.bin(.json)          (bake.py a 30 fps)
saída: S/out_<personagem>/<clipe>.bin.gz e model.json com o clipe novo. Toca uma vez (do início ao fim)."""
import numpy as np, gzip, json, sys, os
S, P, CLIP = sys.argv[1:4]
ini = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
fim = float(sys.argv[5]) if len(sys.argv) > 5 else None
gdir = f'{S}/game_{P}'; odir = f'{S}/out_{P}'; os.makedirs(odir, exist_ok=True)
meta = json.load(open(f'{gdir}/model.json', encoding='utf-8')); V = meta['vertices']
vmap = np.load(f'{S}/uvmap_{P}_0.npy')
SRC, FPS, STEP = 30.0, 10, 0.002

REF = os.environ.get('HC_REF', 'idle')   # 'typing' = gesto sentado (05/12)
c = meta['clips'][REF]
q = np.frombuffer(gzip.decompress(open(f'{gdir}/{c["file"]}', 'rb').read()), dtype='<i2').astype(np.int32).reshape(c['count'], V * 3)
idle = (np.cumsum(q, 0) * c['step']).reshape(c['count'], V, 3)[0]

info = json.load(open(f'{S}/bk/{P}_{CLIP}.bin.json'))
b = np.fromfile(f'{S}/bk/{P}_{CLIP}.bin', dtype='<f4').reshape(info['count'], -1, 3)[:, vmap].astype(np.float64)
n = len(b)
# escala: altura em pé do primeiro quadro = altura do idle do jogo
esc = float(os.environ['HC_ESCALA']) if os.environ.get('HC_ESCALA') else (idle[:, 1].max() - idle[:, 1].min()) / (b[0, :, 1].max() - b[0, :, 1].min())
b *= esc
t1 = (n - 1) / SRC if fim is None else min(fim, (n - 1) / SRC)
T = t1 - ini
count = int(np.floor(T * FPS + 1e-6)) + 1
tt = ini + np.arange(count) / FPS
fr = tt * SRC; a = np.clip(np.floor(fr).astype(int), 0, n - 1); a2 = np.clip(a + 1, 0, n - 1); w = (fr - a)[:, None, None]
f = b[a] * (1 - w) + b[a2] * w
# lugar: x,z pela mediana em relação ao idle; pés no mesmo chão
off = np.median(idle - f[0], axis=0)
if REF == 'idle': off[1] = idle[:, 1].min() - f[0][:, 1].min()   # em pé: pés no chão; sentado: mediana nos 3 eixos
f = f + off
qq = np.round(f / STEP).astype(np.int32).reshape(count, V * 3)
d = qq.copy(); d[1:] -= qq[:-1]
assert np.abs(d).max() < 32767
raw = gzip.compress(d.astype('<i2').tobytes(), 9)
open(f'{odir}/{CLIP}.bin.gz', 'wb').write(raw)
nc = dict(file=f'{CLIP}.bin.gz', fps=FPS, count=count, duration=round(float(T), 4), step=STEP, encoding='delta', distance=0)
for k in ('heads', 'hands'):
    if k in c:
        p = np.array(c[k][:3]); dist = np.linalg.norm(idle - p, axis=1); idx = np.argsort(dist)[:12]
        dd = p - idle[idx].mean(0)
        nc[k] = [round(float(x), 5) for x in (f[:, idx].mean(1) + dd).reshape(-1)]
meta['clips'][CLIP] = nc
meta['source'] = meta.get('source', '') + ' · 1.4.0 Mixamo: ' + CLIP + ' (' + os.environ.get('HC_FONTE', 'Looking Through Files Low') + ')'
json.dump(meta, open(f'{odir}/model.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
rel = dict(escala=round(float(esc), 4), quadros=count, duracao=round(float(T), 2), kb=round(len(raw) / 1024),
           pos_cm=[round(float(x) * 100, 1) for x in off], dif_idle_mm=round(float(np.linalg.norm(idle - f[0], axis=1).mean() * 1000), 1))
json.dump(rel, open(f'{odir}/relatorio.json', 'w'), indent=1)
print(P, CLIP, rel)
