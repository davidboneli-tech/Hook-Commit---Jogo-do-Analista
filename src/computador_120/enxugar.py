"""[1.7.0] Tira do index.html os blocos de texto enormes (o navegador guardava várias cópias deles: ~200 MB).
uso: python enxugar.py pasta   (a pasta que dividir.py acabou de gerar)
Cada bloco vira um script comum em dados/, lido no mesmo lugar e na mesma ordem (funciona também abrindo o arquivo direto):
  <script> comum            -> <script src>
  <script type=application/json id> e <style>  -> script que recria a mesma etiqueta no lugar
Módulos (type="module") eram endereços "data:" enormes, uns dentro dos outros, e o navegador copiava esses endereços dezenas
de vezes (~200 MB). Agora o texto deles vai para dados/ e cada um ganha um endereço curto (blob:) na abertura, no mesmo lugar
e na mesma ordem. Módulo igual continua sendo um só."""
import sys, os, re, json, base64
pasta = sys.argv[1]; MIN = 60_000
arq = os.path.join(pasta, 'index.html'); h = open(arq, encoding='utf-8', newline='').read(); antes = len(h); n = 0
RX = re.compile(r'<(script|style)\b([^>]*)>(.*?)</\1>', re.S)


def um(m):
    global n
    tag, at, txt = m[1], m[2], m[3]
    if len(txt) < MIN or 'src=' in at: return m[0]
    n += 1; nome = 'dados/b%02d.js' % n
    if tag == 'script' and not at.strip(): corpo = txt
    else:
        assert tag == 'style' or 'type="application/json"' in at, at[:80]
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', at))
        corpo = "(()=>{const e=document.createElement(%s),a=%s;for(const k in a)e.setAttribute(k,a[k]);e.textContent=%s;document.currentScript.replaceWith(e);})();" % (json.dumps(tag), json.dumps(attrs), json.dumps(txt, ensure_ascii=False))
    open(os.path.join(pasta, *nome.split('/')), 'w', encoding='utf-8', newline='').write(corpo)
    return '<script src="%s" charset="utf-8"></script>' % nome


# ---- módulos
MOD = re.compile(r'<script type="module" src="data:text/javascript;base64,([A-Za-z0-9+/=]+)"></script>')
DENTRO = re.compile(r'(["\'])data:text/javascript;base64,([A-Za-z0-9+/=]+)\1')
textos, de = [], {}


def modulo(b64):
    t = DENTRO.sub(lambda m: '"hc-mod:%d:"' % modulo(m[2]), base64.b64decode(b64).decode('utf-8'))
    if t not in de: de[t] = len(textos); textos.append(t)   # os de dentro entram antes de quem os usa
    return de[t]


assert h.count('<script type="module"') == len(MOD.findall(h)) >= 3
primeiro = MOD.search(h).start()
h = MOD.sub(lambda m: '<script>hcModulo(%d)</script>' % modulo(m[1]), h)
open(os.path.join(pasta, 'dados', 'm01.js'), 'w', encoding='utf-8', newline='').write(
    "{const T=%s,U=[];for(let i=0;i<T.length;i++)U.push(URL.createObjectURL(new Blob([T[i].replace(/\"hc-mod:(\\d+):\"/g,(_,n)=>JSON.stringify(U[+n]))],{type:'text/javascript'})));"
    "globalThis.hcModulo=n=>document.write('<script type=\"module\" src=\"'+U[n]+'\"><\\/script>');}" % json.dumps(textos, ensure_ascii=False))
h = h[:primeiro] + '<script src="dados/m01.js" charset="utf-8"></script>' + h[primeiro:]
print('módulos', len(textos))
h = RX.sub(um, h)
assert n >= 5, n
open(arq, 'w', encoding='utf-8', newline='').write(h)
print('blocos', n, 'index.html %.1f -> %.1f MB' % (antes / 1e6, len(h) / 1e6))
