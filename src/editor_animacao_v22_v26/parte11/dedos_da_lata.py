"""Põe no "Picking Up" ajustado os dedos do "Pegar a lata" anterior (o Jogador B do Mixamo vem sem dedos) e grava em pequenos.json.
Uso: python dedos_da_lata.py pegar_ajustado.json pequenos_antigo.json pequenos_novo.json"""
import json, sys, re, math
N, V, S = sys.argv[1:4]; n = json.load(open(N)); d = json.load(open(V, encoding='utf-8')); velho = {t['name']: t for t in d['pegar']['tracks']}
DEDO = re.compile(r'Hand(Thumb|Index|Middle|Ring|Pinky)\d'); G, GV, DV = 1.0, 1.35, d['pegar']['duration']   # instante em que pega: agora e antes
def le(tr, t):
    T, W = tr['times'], tr['values']; i = max(k for k in range(len(T) - 1) if T[k] <= t); u = min(1, (t - T[i]) / (T[i+1] - T[i])); a, b = W[i*4:i*4+4], W[i*4+4:i*4+8]
    if sum(x*y for x, y in zip(a, b)) < 0: b = [-x for x in b]
    r = [x + (y-x)*u for x, y in zip(a, b)]; m = math.sqrt(sum(x*x for x in r)); return [round(x/m, 5) for x in r]
c = 0
for tr in n['tracks']:
    if DEDO.search(tr['name']) and tr['name'] in velho:
        c += 1; tr['values'] = [x for t in tr['times'] for x in le(velho[tr['name']], t * GV / G if t < G else min(DV, GV + (t - G) * (DV - GV) / (n['duration'] - G)))]
d['pegar'] = n; json.dump(d, open(S, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(S[-30:], 'dedos', c)
