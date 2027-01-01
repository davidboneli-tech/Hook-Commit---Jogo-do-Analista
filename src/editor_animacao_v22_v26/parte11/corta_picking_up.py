"""Ajusta o "Picking Up" do Mixamo (31/12/2026, baixado pelo David para o Jogador B) à gaveta da máquina de lanches.
O original pega no chão (mão a 0,34 m). Aqui desce só até a mão chegar na gaveta, emenda com a subida e termina em pé com a lata.
Uso: python corta_picking_up.py entrada.json saida.json [fim_da_descida inicio_da_subida]"""
import json, sys, math
E, S = sys.argv[1:3]; B, C = (float(x) for x in (sys.argv[3:5] or (1.15, 2.1)))
A, F, EM, FICA = .35, 3.6, .45, .5          # começo, fim, emenda e parada final (s)
d = json.load(open(E)); s5 = lambda u: u * u * (3 - 2 * u)
def mix(a, b, u):
    if len(a) == 4 and sum(x * y for x, y in zip(a, b)) < 0: b = [-x for x in b]
    r = [x + (y - x) * u for x, y in zip(a, b)]
    if len(a) == 4: m = math.sqrt(sum(x * x for x in r)); r = [x / m for x in r]
    return r
def le(tr, t):
    T, V = tr['times'], tr['values']; n = len(V) // len(T); i = min(len(T) - 2, max(0, int(t * (len(T) - 1) / T[-1]))); u = min(1, max(0, (t - T[i]) / (T[i + 1] - T[i]))); return mix(V[i*n:i*n+n], V[(i+1)*n:(i+1)*n+n], u)
D1, D2 = B - A, F - C; dur = D1 + EM + D2 + FICA; N = round(dur * 30); T = [round(k * dur / N, 4) for k in range(N + 1)]
for tr in d['tracks']:
    V = []; ant = None
    for t in T:
        if t < D1: v = le(tr, A + t)
        elif t < D1 + EM:                    # a descida freia enquanto a subida ganha velocidade
            u = (t - D1) / EM; v = mix(le(tr, B + EM * (u - u * u / 2) * .5), le(tr, C - EM * (1 - u) ** 2 / 2 * .5), s5(u))
        else: v = le(tr, min(F, C + t - D1 - EM))
        if ant and len(v) == 4 and sum(x * y for x, y in zip(ant, v)) < 0: v = [-x for x in v]
        ant = v; V += [round(x, 5 if len(v) == 4 else 2) for x in v]
    tr['times'] = T; tr['values'] = V
d['duration'] = round(dur, 4); d['name'] = 'pegar'; json.dump(d, open(S, 'w'), separators=(',', ':')); print(dur, 'pega em', D1 + EM / 2)
