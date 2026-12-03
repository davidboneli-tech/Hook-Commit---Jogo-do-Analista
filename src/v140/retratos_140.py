"""1.4.0 · retratos novos de prestadores (03/12/2026).
uso como módulo: h = retratos_140.aplicar(h)
- Bia Andrade (cafeteiras): retrato novo do David (bia.png, 03/12). O mesmo bloco (contato_bia) serve o HookZap e as falas
  por viva-voz nas cenas. Conversão igual à dos outros prestadores: 256 x 256, fundo preto, WebP qualidade 85."""
import base64, io, os
from PIL import Image

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '03_modelos_3d_e_animacoes',
                     '02_personagens_e_animacoes', 'prestadores_e_contatos')
TROCAS = {'contato_bia': 'bia.png'}

def _webp(caminho):
    im = Image.open(caminho).convert('RGBA').resize((256, 256), Image.LANCZOS)
    fundo = Image.new('RGB', (256, 256), (0, 0, 0)); fundo.paste(im, mask=im.split()[3])
    b = io.BytesIO(); fundo.save(b, 'WEBP', quality=85)
    return base64.b64encode(b.getvalue()).decode()

def aplicar(h):
    for chave, arquivo in TROCAS.items():
        tag = 'id="hcd-%s">' % chave
        assert h.count(tag) == 1, 'retratos_140: bloco %s não encontrado' % chave
        a = h.index(tag) + len(tag); b = h.index('</script>', a)
        h = h[:a] + _webp(os.path.join(PASTA, arquivo)) + h[b:]
    return h
