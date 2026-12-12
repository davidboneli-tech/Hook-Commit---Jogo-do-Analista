"""1.4.0 · parte 1: tour do computador com a Renata + dicas de 1ª vez + "Rever o tour" no Manual.
uso: python patch_tour.py entrada.html saida.html   (tour.css e tour.js ficam na mesma pasta)
Pode rodar de novo numa build que já tem o tour: troca a versão anterior."""
import sys, re, base64, os
src, dst = sys.argv[1:3]
aqui = os.path.dirname(os.path.abspath(__file__))
ler = lambda n: open(os.path.join(aqui, n), encoding='utf-8').read()
h = open(src, encoding='latin-1').read()   # [1.4.1] 1 byte por letra (só mexe nas camadas base64; ver hcmod.bruto)

# 1. estação: CSS + JS do tour no fim do <body> (depois do desk.js e dos apps)
m = re.search(r'(<script type="application/octet-stream" id="hcd-pagina-estacao_de_trabalho">)([^<]*)(</script>)', h)
assert m, 'estação não encontrada'
est = base64.b64decode(m.group(2)).decode('utf-8')
assert 'hc-desk-v120' in est, 'falta o computador da 1.2.0'
est = re.sub(r'<style id="hc-tour140">.*?</style>\n<script id="hc-tour140-js">.*?</script>\n', '', est, flags=re.S)
bloco = '<style id="hc-tour140">\n' + ler('tour.css') + '\n</style>\n<script id="hc-tour140-js">\n' + ler('tour.js').replace('</script', '<\\/script') + '\n</script>\n'
i = est.rfind('</body>'); assert i > 0
est = est[:i] + bloco + est[i:]
h = h[:m.start(2)] + base64.b64encode(est.encode('utf-8')).decode() + h[m.end(2):]

# 2. campanha: retrato e nome do jogador para o computador
ANCORA = 'root.hcCampaign.painel=painelComputador;root.hcCampaign.painelAcao=painelAcao;'
EXTRA = "\n/* [1.4.0] tour: retrato e nome do jogador */root.hcCampaign.retrato=(id,e)=>portraits[id]?.[e]||portraits[id]?.neutro||'';root.hcCampaign.jogadorNome=()=>name();"
achou = False
for mm in re.finditer(r'<script type="module" src="data:text/javascript;base64,([^"]+)"', h):
    t = base64.b64decode(mm.group(1)).decode('utf-8')
    if 'root.hcCampaign={arrumou' in t:
        assert t.count(ANCORA) == 1, t.count(ANCORA)
        if EXTRA not in t:
            t = t.replace(ANCORA, ANCORA + EXTRA)
            h = h[:mm.start(1)] + base64.b64encode(t.encode('utf-8')).decode() + h[mm.end(1):]
        achou = True; break
assert achou, 'campanha não encontrada'
open(dst, 'w', encoding='latin-1', newline='').write(h)
print('ok', len(h))
