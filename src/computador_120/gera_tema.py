"""Gera tema.css: troca o roxo do tema antigo da estação pelas cores da logo (azul-marinho, verde, dourado, creme).
Lê todos os <style> da página da estação e o CSS da campanha; copia só as declarações com cor roxa, com a cor trocada.
uso: python gera_tema.py estacao.html mod0.js tema.css"""
import sys, re, colorsys
est, mod, saida = sys.argv[1:4]
fontes = re.findall(r'<style[^>]*>(.*?)</style>', open(est, encoding='utf-8').read(), re.S)
t = open(mod, encoding='utf-8').read()
for m in re.finditer(r'(?:HC_CAMPAIGN_COMPUTER_CSS\s*=\s*|const CSS_CODIGO=)`([^`]*)`', t): fontes.append(m.group(1))
import json
for extra in sys.argv[4:]:   # scripts com globalThis.HC_CAMPAIGN_COMPUTER_CSS="..." (string JSON)
    x = open(extra, encoding='utf-8').read()
    m = re.search(r'HC_CAMPAIGN_COMPUTER_CSS=("(?:[^"\\]|\\.)*")', x)
    if m: fontes.append(json.loads(m.group(1)))
HEX = re.compile(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b([0-9a-fA-F]{2})?')
def roxo(hx):
    if len(hx) == 3: hx = ''.join(c*2 for c in hx)
    r, g, b = (int(hx[i:i+2], 16)/255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return (225 <= h*360 <= 300 and s > .18 and l < .97), l
def troca(m, texto=False):
    ok, l = roxo(m.group(1))
    if not ok: return m.group(0)
    alfa = m.group(2) or ''
    if texto: novo = '#2a4059' if l < .6 else '#5f8460'
    else: novo = '#1f2d3d' if l < .3 else '#2a4059' if l < .55 else '#7f9c7c' if l < .72 else '#e9efe6' if l < .88 else '#f4efe3'
    return novo + alfa
regras = []
for css in fontes:
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    for sel, corpo in re.findall(r'([^{}@]+)\{([^{}]*)\}', css):
        sel = sel.strip()
        if not sel or sel.startswith(('from', 'to')) or re.match(r'^\d', sel): continue
        decl = []
        for d in corpo.split(';'):
            if ':' not in d: continue
            p, v = d.split(':', 1); p = p.strip().lower()
            if not HEX.search(v) or not any(roxo(x.group(1))[0] for x in HEX.finditer(v)): continue
            if p.startswith('--'): continue
            v2 = HEX.sub(lambda m: troca(m, p == 'color' or p == 'fill' and False), v).replace('!important', '').strip()
            decl.append(f'{p}:{v2}!important')
        if decl: regras.append(f'{sel}{{{";".join(decl)}}}')
open(saida, 'w', encoding='utf-8').write('/* [1.2.0] gerado por gera_tema.py: roxo do tema antigo → cores da logo */\n' + '\n'.join(regras) + '\n')
print(len(regras), 'regras')
