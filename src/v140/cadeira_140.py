"""1.4.0 · mesa com computador antigo sem a cadeira (pedido do David, 05/12/2026: "tira essa cadeira, só a cadeira", sala dos servidores, 2º andar).
O modelo "novos112-mesa_computador_antigo" (low_poly_computer_desk) traz mesa, computador e cadeira numa malha só.
No modelo, a mesa e o computador ficam todos em z < -0,013 e a cadeira toda em z > 0 (1.108 de 5.482 triângulos).
Aqui os triângulos da cadeira viram um ponto só no canto (0, 0, z máximo): não aparecem e a caixa do modelo fica igual,
então a mesa não muda de tamanho nem de lugar. Vale para o jogo e para o editor (o mesmo trecho existe nos dois).
uso como módulo: h = cadeira_140.aplicar(h)"""

ANCORA = "item.base=await unpack(item.mesh,Float32Array);delete item.mesh;"
JS = ("if(item.id==='novos112-mesa_computador_antigo'){const b=item.base;let zm=-1e9;for(let i=2;i<b.length;i+=6)zm=Math.max(zm,b[i]);"
      "for(let t=0;t<b.length;t+=18){if(Math.min(b[t+2],b[t+8],b[t+14])<=0)continue;for(let k=0;k<3;k++){b[t+k*6]=0;b[t+k*6+1]=0;b[t+k*6+2]=zm;}}}"
      "   /* [1.4.0] sem a cadeira (cadeira_140.py) */")


def aplicar(h):
    c = h.count(ANCORA)
    assert c == 1, ('cadeira', c)
    return h.replace(ANCORA, ANCORA + JS)
