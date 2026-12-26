"""1.7.0 · converte os movimentos novos do JOGADOR (26/12/2026) e monta os clipes compostos.
  xerox      : Sending Fax (homens) / Using A Fax Machine (mulheres), os 6 primeiros segundos
  procurar   : Looking Through Files Low inteiro (só pleno e sênior; o júnior já tinha)
  botao      : Entering Code (em pé, aperta os botões do servidor)
  maquina    : o mesmo aperto e depois Picking Up Object do David (pega o que caiu), para a máquina de lanches
  sofa_fica  : Sitting Idle, pés no chão, no lugar do sentado do jogo (typing)
  sofa_sit   : Stand To Sit, do parado (idle) até o primeiro quadro do sofa_fica
  sofa_rise  : Sit To Stand, do sofa_fica até o parado
uso: python conv_jogador_170.py S personagem saida   HC_SO=botao,maquina refaz só esses (lê S/game_<p>, S/uv_<p>.bin e S/bk/<p>_<clipe>.bin)"""
import numpy as np, gzip, json, sys, os
S, P, OUT = sys.argv[1:4]
g = f'{S}/game_{P}'; meta = json.load(open(g + '/model.json', encoding='utf-8')); V = meta['vertices']
SRC, FPS, STEP = 30.0, 10, .002
os.makedirs(OUT, exist_ok=True); rel = {}
# mapa de UV: cada vértice do jogo -> vértice do FBX
guv = np.array(meta['uv']).reshape(-1, 2); d = np.fromfile(f'{S}/uv_{P}.bin', dtype=np.dtype([('v', '<i4'), ('u', '<f4'), ('w', '<f4')]))
vmap = None
for flip in (False, True):
    t = np.stack([d['u'], 1 - d['w'] if flip else d['w']], 1); q = np.round(t, 3)
    best = np.empty(len(guv)); idx = np.empty(len(guv), int)
    for i in range(0, len(guv), 400):
        D = ((guv[i:i + 400, None].astype('f4') - t[None]) ** 2).sum(-1); idx[i:i + 400] = D.argmin(1); best[i:i + 400] = np.sqrt(D.min(1))
    rel['uv_flip%d' % flip] = round(float((best < 1e-3).mean()), 4)
    if (best < 1e-3).mean() > .999: vmap = d['v'][idx]; break
if vmap is None: print(P, 'SEM MAPA', rel); raise SystemExit(1)


def jogo(nome):
    c = meta['clips'][nome]; q = np.frombuffer(gzip.decompress(open(f'{g}/{c["file"]}', 'rb').read()), dtype='<i2').astype(np.int32).reshape(c['count'], V * 3)
    return (np.cumsum(q, 0) * c['step']).reshape(c['count'], V, 3)[0]


def assado(nome):
    i = json.load(open(f'{S}/bk/{P}_{nome}.bin.json')); return np.fromfile(f'{S}/bk/{P}_{nome}.bin', dtype='<f4').reshape(i['count'], -1, 3)[:, vmap].astype(np.float64)


idle, typing = jogo('idle'), jogo('typing')
alt = lambda f: f[:, 1].max() - f[:, 1].min()
SO = [x for x in os.environ.get('HC_SO', '').split(',') if x]
if SO: rel = json.load(open(OUT + '/relatorio.json'))
ESC = rel['escala'] if SO else alt(idle) / alt(assado('xerox')[0])
suave = lambda x: x * x * (3 - 2 * x)


def quadros(b, ini, fim, vel=1.0):   # amostra b (30 fps) de ini a fim (s), a 10 fps; fim < ini toca ao contrário
    n = max(2, int(round(abs(fim - ini) / vel * FPS)) + 1); fr = np.clip(np.linspace(ini, fim, n) * SRC, 0, len(b) - 1)
    a = np.floor(fr).astype(int); c = np.minimum(a + 1, len(b) - 1); w = (fr - a)[:, None, None]; return b[a] * (1 - w) + b[c] * w


def grava(nome, f, tipo, extra=None):
    qq = np.round(f / STEP).astype(np.int32).reshape(len(f), V * 3); d = qq.copy(); d[1:] -= qq[:-1]; assert np.abs(d).max() < 32767
    raw = gzip.compress(d.astype('<i2').tobytes(), 9); open(f'{OUT}/{nome}.bin.gz', 'wb').write(raw)
    T = (len(f) - 1) / FPS; c = dict(file=nome + '.bin.gz', fps=FPS, count=len(f), duration=round(T, 4), step=STEP, encoding='delta', distance=0)
    ci = meta['clips']['idle']
    for k in ('heads', 'hands'):
        p = np.array(ci[k][:3]); ix = np.argsort(np.linalg.norm(idle - p, axis=1))[:12]; c[k] = [round(float(x), 5) for x in (f[:, ix].mean(1) + p - idle[ix].mean(0)).reshape(-1)]
    json.dump(c, open(f'{OUT}/{nome}.json', 'w', encoding='utf-8'))
    rel[nome] = dict(s=round(T, 1), kb=len(raw) // 1024, salto_cm=round(float(np.abs(np.diff(f, axis=0)).max() * 100), 1), chao_cm=round(float((f[..., 1].min(1) - idle[:, 1].min()).min() * 100), 1))


def em_pe(b):   # mesmo lugar do parado, pés no mesmo chão
    off = np.median(idle - b[0], axis=0); off[1] = idle[:, 1].min() - b[0][:, 1].min(); return b + off


if not SO: grava('xerox', em_pe(quadros(assado('xerox') * ESC, 0, 6)), 'pe')
if not SO and os.path.exists(f'{S}/bk/{P}_procurar.bin'): grava('procurar', em_pe(quadros(assado('procurar') * ESC, 0, 14.4)), 'pe')
ap = em_pe(quadros(assado('botao') * ESC, 1.5, 6.3)); pg = em_pe(quadros(assado('pegar') * ESC, .1, 2.7))


def volta(f, n=6):   # os últimos quadros voltam ao parado
    for k in range(n): w = suave((k + 1) / n); f[len(f) - n + k] = f[len(f) - n + k] * (1 - w) + idle * w
    return f


grava('botao', volta(ap.copy()), 'pe')
a = ap[:44].copy()   # até 4,3 s (a mão já desceu); 0,3 s de passagem para o pegar
for k in range(4): w = suave((k + 1) / 5); a[40 + k] = a[40 + k] * (1 - w) + pg[0] * w
grava('maquina', volta(np.concatenate([a, pg])), 'pe')
if SO: rel['escala'] = ESC; json.dump(rel, open(OUT + '/relatorio.json', 'w'), indent=1); print(P, json.dumps({k: rel[k] for k in ('botao', 'maquina')})); raise SystemExit
fica = quadros(assado('fica') * ESC, 0, 4.2); off = np.median(typing - fica[0], axis=0); off[1] = idle[:, 1].min() - fica[0][:, 1].min(); fica = fica + off
grava('sofa_fica', np.concatenate([fica, fica[-2::-1]]), 'sentado')   # vai e volta: o laço não tem pulo
for nome, fonte, A, B in (('sofa_sit', 'sit', idle, fica[0]), ('sofa_rise', 'rise', fica[0], idle)):
    b = assado(fonte) * ESC; f = quadros(b, 0, (len(b) - 1) / SRC); tt = np.arange(len(f)) / FPS; T = tt[-1]
    a0, a1 = np.median(A - f[0], axis=0), np.median(B - f[-1], axis=0); f = f + a0 + (a1 - a0) * suave(tt / T)[:, None, None]
    for k, t in enumerate(tt):
        wa, wb = suave(max(0, 1 - t / .4)), suave(max(0, 1 - (T - t) / .4)); f[k] = f[k] * (1 - wa - wb) + A * wa + B * wb
    f[..., 1] -= np.minimum(0, f[..., 1].min(1) - idle[:, 1].min())[:, None]   # pé nunca entra no chão
    grava(nome, f, 'troca')
rel['escala'] = round(float(ESC), 4); json.dump(rel, open(OUT + '/relatorio.json', 'w'), indent=1); print(P, json.dumps(rel))
