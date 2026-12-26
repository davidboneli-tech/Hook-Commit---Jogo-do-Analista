"""1.4.1: trilha da mão ESQUERDA (maoE) de um clipe novo de player, feito pelo convert_novo.py.
A trilha 'hands' do convert_novo segue a mão direita do idle; no Drinking quem leva o copo à boca é a esquerda.
Pega os 12 vértices mais perto do ponto da mão direita espelhado em x (no idle) e segue esses vértices no clipe.
uso: python mao_esq_141.py S personagem clipe   (grava maoE no S/out_<p>/model.json e imprime altura da mão no tempo)"""
import numpy as np, gzip, json, sys
S, P, CLIP = sys.argv[1:4]
g = json.load(open(f'{S}/game_{P}/model.json', encoding='utf-8')); V = g['vertices']
def quadros(meta, d, nome):
    c = meta['clips'][nome]
    q = np.frombuffer(gzip.decompress(open(f'{d}/{c["file"]}', 'rb').read()), dtype='<i2').astype(np.int32).reshape(c['count'], V * 3)
    return (np.cumsum(q, 0) * c['step']).reshape(c['count'], V, 3), c
idle, ci = quadros(g, f'{S}/game_{P}', 'idle')
o = json.load(open(f'{S}/out_{P}/model.json', encoding='utf-8'))
f, c = quadros(o, f'{S}/out_{P}', CLIP)
p = np.array(ci['hands'][:3]) * [-1, 1, 1]
dist = np.linalg.norm(idle[0] - p, axis=1); idx = np.argsort(dist)[:12]
print('mão esq no idle: dist média dos vértices', round(float(dist[idx].mean()), 3))
dd = p - idle[0][idx].mean(0)
tr = f[:, idx].mean(1) + dd
c['maoE'] = [round(float(x), 5) for x in tr.reshape(-1)]
json.dump(o, open(f'{S}/out_{P}/model.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
hd = np.array(c['heads']).reshape(-1, 3)
for i in range(0, len(tr), 5): print(round(i / c['fps'], 1), 'y', round(float(tr[i, 1]), 2), 'cabeça', round(float(np.linalg.norm(tr[i] - hd[i])), 2))
