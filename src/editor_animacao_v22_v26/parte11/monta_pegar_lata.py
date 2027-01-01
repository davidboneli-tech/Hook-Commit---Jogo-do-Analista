"""Refaz o "Pegar a lata" (clipe `pegar`) dos 6 jogadores: a pessoa se inclina de leve até a saída da máquina.
Descida e subida = começo de `looking_through_files_low`, ida e volta. As pernas param cedo (LEGS) e só o tronco desce mais (Z),
porque o David não quer que a pessoa se agache ("não precisa tudo isso para pegar uma lata"); braço direito no fim = última pose do
"Picking Up Object" do Mixamo (que sozinho pega na altura do peito). Uso: python monta_pegar_lata.py origem_p destino_p"""
import json, sys, math, os
O, D = sys.argv[1:3]
A, Z, LEGS, DESCE, PARA, SOBE, FICA = .3, 1.55, .98, 1.2, .4, 1.25, .9
PERNAS = ('mixamorigHips', 'mixamorigLeftUpLeg', 'mixamorigLeftLeg', 'mixamorigLeftFoot', 'mixamorigLeftToe', 'mixamorigRightUpLeg', 'mixamorigRightLeg', 'mixamorigRightFoot', 'mixamorigRightToe')
BR = {'mixamorigRight' + n for n in ('Shoulder', 'Arm', 'ForeArm', 'Hand')}
s5 = lambda u: u * u * (3 - 2 * u)
def le(tr, t):
    T, V = tr['times'], tr['values']; n = len(V) // len(T)
    if t >= T[-1]: return V[-n:]
    i = max(k for k in range(len(T)) if T[k] <= t); u = (t - T[i]) / (T[i + 1] - T[i]); return mix(V[i*n:i*n+n], V[(i+1)*n:(i+1)*n+n], u)
def mix(a, b, u):
    if len(a) == 4 and sum(x * y for x, y in zip(a, b)) < 0: b = [-x for x in b]
    r = [x + (y - x) * u for x, y in zip(a, b)]
    if len(a) == 4: m = math.sqrt(sum(x * x for x in r)); r = [x / m for x in r]
    return r
def fonte(t, Z=Z):   # instante do movimento da gaveta: desce freando, para, volta
    if t < DESCE: u = t / DESCE; return A + (Z - A) * (u + u * u - u ** 3)      # começa na velocidade normal e freia no fim
    if t < DESCE + PARA: return Z
    u = min(1, (t - DESCE - PARA) / SOBE); return Z - (Z - A) * s5(u)
for i in ('jogador_ma', 'jogador_mb', 'jogador_mc', 'jogador_fa', 'jogador_fb', 'jogador_fc'):
    f = f'{O}/{i}/pequenos.json'; d = json.load(open(f, encoding='utf-8')); low, pg = d['looking_through_files_low'], d['pegar']
    dur = DESCE + PARA + SOBE + FICA; N = round(dur * 30); T = [round(k * dur / N, 4) for k in range(N + 1)]
    fim = {t['name']: t['values'][-4:] for t in pg['tracks'] if t['type'] == 'quaternion'}; out = []
    for tr in low['tracks']:
        o = tr['name'].split('.')[0]; V = []; ant = None
        for t in T:
            v = le(tr, fonte(t, .95) if o.startswith(('mixamorigLeftShoulder', 'mixamorigLeftArm', 'mixamorigLeftForeArm', 'mixamorigLeftHand')) else fonte(t, LEGS if o.startswith(PERNAS) else Z))   # braço esquerdo solto
            if tr['type'] == 'quaternion':
                if o in BR or o.startswith('mixamorigRightHand'):
                    a, b = (DESCE + PARA + .25, DESCE + PARA + SOBE) if o in BR else (DESCE - .1, DESCE + PARA)   # os dedos fecham na lata antes do braço
                    v = mix(v, fim[tr['name']], s5(max(0, min(1, (t - a) / (b - a)))))
                if ant and sum(x * y for x, y in zip(ant, v)) < 0: v = [-x for x in v]
                ant = v
            V += [round(x, 5 if tr['type'] == 'quaternion' else 2) for x in v]
        out.append({'name': tr['name'], 'type': tr['type'], 'times': T, 'values': V})
    d['pegar'] = {**pg, 'duration': round(dur, 4), 'tracks': out}
    os.makedirs(f'{D}/{i}', exist_ok=True); json.dump(d, open(f'{D}/{i}/pequenos.json', 'w', encoding='utf-8'), separators=(',', ':'))
    print(i, dur, len(out), os.path.getsize(f) // 1024, '->', os.path.getsize(f'{D}/{i}/pequenos.json') // 1024, 'KB')
