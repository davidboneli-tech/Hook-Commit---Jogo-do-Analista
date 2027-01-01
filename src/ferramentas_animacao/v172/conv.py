"""1.7.1 · movimentos do editor (assados a 10 quadros/s, já no mapa de vértices do jogo) -> clipes do jogo.
uso: python conv.py saida k de      saida/<id do jogo>/<clipe>.bin.gz + <clipe>.json + relatorio.json"""
import numpy as np, gzip, json, sys, os
from lista import L
from mapa import jogo_id
FPS, STEP = 10, .002
suave = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
med = lambda a, b: np.median(a - b, axis=0)


class Pessoa:
    def __init__(s, i):
        s.i = i; s.g = jogo_id(i); s.meta = json.load(open(f'jogo/{s.g}/model.json', encoding='utf-8')); s.V = s.meta['vertices']
        s.idle = s.jogo('idle')[0]; s.chao = s.idle[:, 1].min(); s.rel = {}; s.sit = {}; s.esc = 1.; s.esc = s.escala()

    def jogo(s, n):
        c = s.meta['clips'][n]; b = np.fromfile(f'jogo/{s.g}/{os.path.basename(c["file"])[:-3]}', '<i2').astype(np.int32).reshape(c['count'], -1)
        return (np.cumsum(b, 0) * c['step']).reshape(c['count'], s.V, 3)

    def escala(s):   # [1.7.2] o boneco do editor é maior que o do jogo: razão entre pares de vértices vizinhos (rígidos)
        r = np.random.default_rng(1); a = r.integers(0, s.V, 500); b = np.array([np.argsort(((s.idle - s.idle[x]) ** 2).sum(1))[30] for x in a])
        L = lambda v: np.linalg.norm(v[a] - v[b], axis=1); l0 = L(s.idle); o = []
        for k in ('maquina1', 'pegar', 'xerox', 'celular_pe'):
            x = s.bk(k)
            if x: o += [np.median(L(x[0][n]) / l0) for n in range(0, len(x[0]), 8)]
        return float(np.median(o))

    def bk(s, slot):
        f = f'bk/{s.i}__{slot}'
        if not os.path.exists(f + '.json'): return None
        j = json.load(open(f + '.json')); v = np.fromfile(f + '.bin', '<f4').reshape(j['n'], -1, 3).astype(float) / s.esc
        j['H'] = (np.array(j['H']) / s.esc).tolist()
        if j['T']: q = np.array(j['T']); q[:, :3] /= s.esc; j['T'] = q.tolist(); j['obj']['escala'] = (j['obj'].get('escala') or 1) / s.esc
        return v, j

    def grava(s, nome, f, obj=None, **extra):
        q = np.round(f / STEP).astype(np.int32).reshape(len(f), -1); d = q.copy(); d[1:] -= q[:-1]; assert np.abs(d).max() < 32767
        p = f'{OUT}/{s.g}'; os.makedirs(p, exist_ok=True); raw = gzip.compress(d.astype('<i2').tobytes(), 9); open(f'{p}/{nome}.bin.gz', 'wb').write(raw)
        T = (len(f) - 1) / FPS; c = dict(file=nome + '.bin.gz', fps=FPS, count=len(f), duration=round(T, 4), step=STEP, encoding='delta', distance=0, **extra); ci = s.meta['clips']['idle']
        for k in ('heads', 'hands'):
            a = np.array(ci[k][:3]); ix = np.argsort(np.linalg.norm(s.idle - a, axis=1))[:12]; c[k] = [round(float(x), 4) for x in (f[:, ix].mean(1) + a - s.idle[ix].mean(0)).reshape(-1)]
        if obj: c['obj'] = obj
        json.dump(c, open(f'{p}/{nome}.json', 'w')); s.rel[nome] = dict(s=round(T, 1), kb=len(raw) // 1024, salto=round(float(np.abs(np.diff(f, axis=0)).max() * 100), 1), chao=round(float((f[..., 1].min(1) - s.chao).min() * 100), 1))


def objeto(j, off, a, b, n=None, t0=0.):   # transformação do objeto por quadro (7 números), já deslocada
    o = j['obj']
    if not o or not j['T']: return None
    T = np.array(j['T'][a:b]); T[:, :3] += off if np.ndim(off) == 1 else off[:len(T)]
    return dict(id=o['id'], ini=round(max(0, (o.get('ini') or 0) - a / FPS + t0), 2), fim=round(min(999, (o.get('fim') if o.get('fim') is not None else 999) - a / FPS + t0), 2), escala=o.get('escala', 1), t0=t0, m=[round(float(x), 4) for x in T.reshape(-1)])


def mistura(f, k, alvo, obj=None):   # os últimos k quadros vão para "alvo"
    for n in range(k): w = suave((n + 1) / k); f[len(f) - k + n] = f[len(f) - k + n] * (1 - w) + alvo * w
    return f


def laco(b, a, n, k):   # trecho de n quadros a partir de a que emenda com o começo
    f = b[a:a + n].copy()
    for m in range(k):
        w = suave((m + 1) / k); ant = a - k + m
        f[n - k + m] = f[n - k + m] * (1 - w) + (b[ant] if a >= k else b[a]) * w
    return f


def melhor_laco(b, n, ini, fim):   # começo em que o quadro final mais parece o anterior ao inicial
    r = [(np.abs(b[a] - b[a + n]).mean(), a) for a in range(ini, min(fim, len(b) - n - 1) + 1)] or [(0, ini)]
    return min(r)[1]


AJ = json.load(open('ajuste.json', encoding='utf-8')) if os.path.exists('ajuste.json') else {}
POSTO = {'helena': 'Helena', 'marcos': 'Marcos', 'patricia': 'Patrícia', 'renata': 'Renata', 'sergio': 'Sérgio', 'arnaldo': 'Arnaldo', 'eduardo': 'Eduardo', 'roberto': 'Roberto', 'diego': 'Diego', 'tereza': 'Tereza', 'lucia': 'Secretária', 'caio': 'Apoio 1', 'bianca': 'Apoio 2', 'camila': 'Recepcionista'}


def no_chao(f, piso, B=.38):   # a sola não passa do piso: a canela encurta um pouco, só de 38 cm para baixo
    for k in range(len(f)):
        p = piso[k] if np.ndim(piso) else piso; y = f[k, :, 1]; m = y.min()
        if m < p: q = y < p + B; y[q] = p + B - (p + B - y[q]) * B / (p + B - m)
    return f


def faz(i):
    s = Pessoa(i); PS = json.load(open('postos.json', encoding='utf-8')); n0 = POSTO.get(i); piso = -(AJ[n0][0] + PS[n0][1].get('y', 0)) if n0 else 0.
    piso += s.chao; I = s.idle; J = i.startswith('jogador')
    x = s.bk('typing'); typ = s.jogo('typing')[0]
    if x:
        b, j = x; h = np.array(j['H'][0]); ix = lambda p: np.argsort(((b[0] - p) ** 2).sum(1))[:60]
        hq, md, me = ix(h[:3]), ix(h[6:9]), ix(h[9:12]); O = s.jogo('typing').mean(0); N = b.mean(0)
        dq = O[hq].mean(0) - N[hq].mean(0); dm = (O[md].mean(0) - N[md].mean(0) + O[me].mean(0) - N[me].mean(0)) / 2
        off = np.array([(dq[0] + dm[0]) / 2, dm[1] * .6 + dq[1] * .4, dm[2]])   # mãos no teclado em que já estavam; altura entre mãos e quadril
        if not i.startswith('jogador'): off = dq   # colega: quadril no lugar do antigo; a altura e o recuo ficam em HC_AJUSTE_SENTADO
        s.rel['typing_ajuste'] = dict(quadril=dq.round(3).tolist(), maos=dm.round(3).tolist(), usado=off.round(3).tolist())
        b = b + off; n = min(80, len(b) - 7); a = melhor_laco(b, n, 6, len(b)) if len(b) > n + 7 else 6
        if len(b) < 70: n = len(b) - 7; a = 6
        f = laco(b, a, n + 1, 6); no_chao(f, piso); ob = objeto(j, off, a, a + n + 1); s.grava('typing', f, ob); typ = f[0]
    fim_senta = typ
    # sentar e levantar: o corpo vai do parado ao sentado; o jogo leva a âncora de um ao outro (desl = quanto o corpo anda)
    F = s.bk('fica')
    if F:
        b, j = F; h = b[0]; off = med(typ, h); off[1] = s.chao - h[:, 1].min(); b = b + off; v = np.concatenate([b[:43], b[41::-1]]); s.grava('sofa_fica', v); fica = v[0]
    pares = [('sit', 'rise', 'sit', 'rise', typ), ('sofa_sit', 'sofa_rise', 'sit', 'rise', fica)] if J else [('sit', 'rise', 'cad_senta', 'cad_levanta', typ), ('sofa_sit', 'sofa_rise', 'cad_senta', 'cad_levanta', typ)]
    for ns, nl, fs, fl, fim in pares:
        for nome, fonte, A, B, sg in ((ns, fs, I, fim, 1), (nl, fl, fim, I, 0)):
            x = s.bk(fonte)
            if not x: continue
            f = x[0].copy(); tt = np.arange(len(f)) / FPS; T = tt[-1]; ix = np.argsort(((f[0] - np.array(x[1]['H'][0][:3])) ** 2).sum(1))[:80]
            def desl(q, alvo): d = alvo[ix].mean(0) - q[ix].mean(0); return d
            a0, a1 = desl(f[0], A), desl(f[-1], B)
            if sg: a0[1] = s.chao - f[0][:, 1].min()
            else: a1[1] = s.chao - f[-1][:, 1].min()
            anda = float(abs((a1 - a0)[2])); f = f + a0 + (a1 - a0) * suave(tt / T)[:, None, None]
            for k, t in enumerate(tt):
                wa, wb = suave(1 - t / .4), suave(1 - (T - t) / .4); f[k] = f[k] * (1 - wa - wb) + A * wa + B * wb
            if ns == 'sit': u = suave(tt / T); u = u if sg else 1 - u; no_chao(f, s.chao + (piso - s.chao) * u)
            else: f[..., 1] -= np.minimum(0, f[..., 1].min(1) - s.chao)[:, None]
            s.grava(nome, f, anda=round(anda, 3))
    def pe(b): o = med(I, b[0]); o[1] = s.chao - np.percentile(b[..., 1].min(1), 50); return o
    for slot, nome, mx in (('celular_pe', 'celular_pe', 150), ('drink_pe', 'drink_pe', 150), ('xerox', 'xerox', 61), ('procurar', 'procurar', 200)):
        x = s.bk(slot)
        if not x: continue
        b, j = x; off = pe(b); b = b + off; n = min(mx, len(b)); f = b[:n].copy()
        if slot == 'celular_pe':
            a = melhor_laco(b, n - 1, 6, 45) if len(b) > n + 8 else 0; f = laco(b, a, n, 10); o = objeto(j, off, a, a + n)
            if o: o['ini'] = 0; o['fim'] = 999
        else: f = mistura(f, 7, I); o = objeto(j, off, 0, n)
        s.grava(nome, f, o)
    m, p = s.bk('maquina1'), s.bk('pegar')
    if m and p:   # aperta os botões (até a mão descer) e pega a lata
        b, j = m; b = b + pe(b); q, jq = p; oq = pe(q); q = q + oq
        ini = 15; ap = b[ini:59].copy(); K = 5
        for k in range(K): w = suave((k + 1) / (K + 1)); ap[len(ap) - K + k] = ap[len(ap) - K + k] * (1 - w) + q[0] * w
        t0 = len(ap) / FPS; o = objeto(jq, oq, 0, len(q)); o['ini'] = round(o['ini'] + t0, 2); o['fim'] = 999; o['t0'] = t0
        s.grava('maquina', mistura(np.concatenate([ap, q]), 4, I), o)
    x = s.bk('fala')
    if x: b, j = x; h = b[0]; off = med(typ, h); n = min(80, len(b) - 7); s.grava('fala', no_chao(laco(b + off, 6, n, 6), piso))
    x = s.bk('walk')
    if x:
        b, j = x; o = med(I, b.mean(0)); o[1] = s.chao - b[..., 1].min(); s.grava('walk', b + o)
    json.dump(s.rel, open(f'{OUT}/{s.g}/relatorio.json', 'w'), indent=1); return s.rel


if __name__ == '__main__':
    OUT, k, de = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    ids = sys.argv[4:] or list(L)[k::de]
    for i in ids:
        r = faz(i); print(i, json.dumps(r), flush=True)
