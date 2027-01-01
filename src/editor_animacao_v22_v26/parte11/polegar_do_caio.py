"""O polegar esquerdo do Caio veio do Mixamo preso ao osso dos outros dedos (LeftHandIndex*) e esticava como um palito quando a mão fechava.
Prende o polegar inteiro ao osso da mão, como já é na mão direita. Não muda a forma nem os outros pontos.
Uso: python polegar_do_caio.py modelo_entrada.json modelo_saida.json"""
import json, sys
import numpy as np
E, S = sys.argv[1:3]; d = json.load(open(E, encoding='utf-8')); at = d['geometries'][0]['data']['attributes']; sk = d['skeletons'][0]
nomes = {}
def anda(o):
    nomes[o['uuid']] = o.get('name', '').replace('mixamorig', '').replace(':', '')
    for c in o.get('children', []): anda(c)
    if o.get('type') == 'SkinnedMesh': d['_bm'] = o['bindMatrix']
anda(d['object']); osso = [nomes[u] for u in sk['bones']]; mao = osso.index('LeftHand')
m4 = lambda a: np.array(a, float).reshape(4, 4).T
M = m4(sk['boneInverses'][mao]) @ m4(d.pop('_bm'))
P = np.array(at['position']['array'], float).reshape(-1, 3); p = (np.c_[P, np.ones(len(P))] @ M.T)[:, :3]
I = np.array(at['skinIndex']['array']).reshape(-1, 4); W = np.array(at['skinWeight']['array'], float).reshape(-1, 4)
dedo = np.array([n.startswith('LeftHandIndex') for n in osso])[I] & (W > 0)
x, y, z = p.T
pol = (np.linalg.norm(p, axis=1) < 16) & (x < -2.4) & (y > 1) & (y < 8.2) & ((z > .75) | (x < -3)) & dedo.any(1)
for v in np.where(pol)[0]: I[v] = [mao, 0, 0, 0]; W[v] = [1, 0, 0, 0]
at['skinIndex']['array'] = I.ravel().tolist(); at['skinWeight']['array'] = W.ravel().tolist()
json.dump(d, open(S, 'w', encoding='utf-8'), separators=(',', ':')); print('pontos do polegar presos à mão:', int(pol.sum()), 'de', len(P))
