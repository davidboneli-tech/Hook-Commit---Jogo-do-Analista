"""Placas de banheiro (masculino azul, feminino rosa) como .glb para o editor de cenário e o jogo.
uso: python placas_banheiro.py pasta_saida
O editor e o jogo pintam pela cor dos vértices (sem imagem), então o boneco é geometria branca na frente da placa.
Medidas em metros: placa 20 x 24 cm, 1 cm de espessura, frente para +Z, base em y=0."""
import json, struct, sys, os, math
import numpy as np

def srgb_lin(h):
    return [round((int(h[i:i+2], 16) / 255) ** 2.2, 5) for i in (1, 3, 5)] + [1.0]

class Malha:
    def __init__(s): s.P = []; s.I = []
    def tri(s, a, b, c):
        n = len(s.P); s.P += [a, b, c]; s.I += [n, n + 1, n + 2]
    def quad(s, a, b, c, d):
        s.tri(a, b, c); s.tri(a, c, d)

def caixa(m, x0, y0, z0, x1, y1, z1):
    v = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    for f in [(4,5,6,7),(1,0,3,2),(0,4,7,3),(5,1,2,6),(3,7,6,2),(0,1,5,4)]:
        m.quad(*[v[k] for k in f])

def retangulo(m, x0, y0, x1, y1, z):
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z))

def trapezio(m, xc, y0, larg0, y1, larg1, z):
    m.quad((xc-larg0/2,y0,z),(xc+larg0/2,y0,z),(xc+larg1/2,y1,z),(xc-larg1/2,y1,z))

def circulo(m, xc, yc, r, z, n=28):
    for k in range(n):
        a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n
        m.tri((xc,yc,z),(xc+r*math.cos(a),yc+r*math.sin(a),z),(xc+r*math.cos(b),yc+r*math.sin(b),z))

def boneco(m, tipo, z):
    c = 0.0; cm = 0.01
    circulo(m, c, 18.6*cm, 2.1*cm, z)                       # cabeça
    if tipo == 'masculino':
        retangulo(m, -3.0*cm, 9.6*cm, 3.0*cm, 15.6*cm, z)   # tronco
        retangulo(m, -4.6*cm, 10.4*cm, -3.4*cm, 15.6*cm, z) # braços
        retangulo(m, 3.4*cm, 10.4*cm, 4.6*cm, 15.6*cm, z)
        retangulo(m, -2.6*cm, 3.6*cm, -0.4*cm, 9.6*cm, z)   # pernas
        retangulo(m, 0.4*cm, 3.6*cm, 2.6*cm, 9.6*cm, z)
    else:
        trapezio(m, c, 7.6*cm, 9.0*cm, 15.6*cm, 4.6*cm, z)  # vestido
        retangulo(m, -4.4*cm, 10.6*cm, -3.3*cm, 15.2*cm, z) # braços
        retangulo(m, 3.3*cm, 10.6*cm, 4.4*cm, 15.2*cm, z)
        retangulo(m, -2.1*cm, 3.6*cm, -0.7*cm, 7.6*cm, z)   # pernas
        retangulo(m, 0.7*cm, 3.6*cm, 2.1*cm, 7.6*cm, z)

def glb(prims, mats, arq):
    """prims: lista de (Malha, índice do material)"""
    bin_, bvs, accs, meshp = b'', [], [], []
    def add(arr, alvo):
        nonlocal bin_
        while len(bin_) % 4: bin_ += b'\0'
        b = arr.tobytes(); bvs.append({'buffer': 0, 'byteOffset': len(bin_), 'byteLength': len(b), 'target': alvo}); bin_ += b
        return len(bvs) - 1
    for m, mi in prims:
        P = np.array(m.P, '<f4'); I = np.array(m.I, '<u2')
        bp = add(P, 34962); accs.append({'bufferView': bp, 'componentType': 5126, 'count': len(P), 'type': 'VEC3', 'min': P.min(0).tolist(), 'max': P.max(0).tolist()})
        bi = add(I, 34963); accs.append({'bufferView': bi, 'componentType': 5123, 'count': len(I), 'type': 'SCALAR'})
        meshp.append({'attributes': {'POSITION': len(accs) - 2}, 'indices': len(accs) - 1, 'material': mi})
    while len(bin_) % 4: bin_ += b'\0'
    J = {'asset': {'version': '2.0', 'generator': 'placas_banheiro.py'}, 'scene': 0, 'scenes': [{'nodes': [0]}],
         'nodes': [{'mesh': 0, 'name': os.path.basename(arq)[:-4]}], 'meshes': [{'primitives': meshp}],
         'materials': [{'name': n, 'pbrMetallicRoughness': {'baseColorFactor': c, 'metallicFactor': 0, 'roughnessFactor': .6}} for n, c in mats],
         'accessors': accs, 'bufferViews': bvs, 'buffers': [{'byteLength': len(bin_)}]}
    js = json.dumps(J, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(bin_)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(bin_), 0x004E4942) + bin_
    open(arq, 'wb').write(out); return len(out)

CORES = {'masculino': '#1E6FD9', 'feminino': '#E0528F'}
if __name__ == '__main__':
    pasta = sys.argv[1]
    for tipo, cor in CORES.items():
        placa = Malha(); caixa(placa, -0.10, 0.0, -0.005, 0.10, 0.24, 0.005)
        moldura = Malha()   # filete branco a 1 cm da borda
        for x0, y0, x1, y1 in [(-.09, .01, .09, .016), (-.09, .224, .09, .23), (-.09, .01, -.084, .23), (.084, .01, .09, .23)]:
            retangulo(moldura, x0, y0, x1, y1, 0.007)
        b = Malha(); boneco(b, tipo, 0.007)
        n = glb([(placa, 0), (moldura, 1), (b, 1)], [('placa', srgb_lin(cor)), ('branco', srgb_lin('#FFFFFF'))],
                os.path.join(pasta, 'placa_banheiro_%s.glb' % tipo))
        print(tipo, n, 'bytes')
