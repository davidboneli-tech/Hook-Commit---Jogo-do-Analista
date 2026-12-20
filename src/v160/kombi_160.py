"""Foto nova da vitrine da kombi (feita pelo GPT, mandada pelo David em 19/12/2026).
A imagem não foi retocada: só reduzida para 1600 px de largura (kombi_vitrine_1981.jpg, nesta pasta).
Troca a foto que abre ao clicar na vitrine (IMG_VITRINE). A peça do cenário não muda."""
import os, base64
import hcmod

A = 'const IMG_VITRINE=("data:image/jpeg;base64,"+hcDado("c342434d6fdf033c"));'


def aplicar(h):
    jpg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kombi_vitrine_1981.jpg'), 'rb').read()
    B = 'const IMG_VITRINE="data:image/jpeg;base64,' + base64.b64encode(jpg).decode() + '";   /* [1.6.0] foto nova do David */'
    return hcmod.trocar(h, A, B, 'kombi: foto nova da vitrine')
