"""Troca os módulos JavaScript embutidos como "data:text/javascript;base64,..." por arquivos .js de verdade em dados/js/.
Motivo: páginas publicadas (claude.ai) só carregam código de arquivos publicados junto; data: pode ser bloqueado.
uso: python extrair_modulos.py pasta   (pasta com index.html, já dividida por dividir.py)"""
import sys, os, re, json, base64, hashlib
pasta = sys.argv[1]
destino = os.path.join(pasta, 'dados', 'js'); os.makedirs(destino, exist_ok=True)
RE_DATA = re.compile(r'''["']data:text/javascript;base64,([A-Za-z0-9+/=]+)["']''')
feitos = {}

def gravar(codigo_b64, nome=None):
    """grava o módulo (e, antes, os módulos que ele importa) e devolve o nome do arquivo"""
    if codigo_b64 in feitos: return feitos[codigo_b64]
    t = base64.b64decode(codigo_b64).decode('utf-8')
    t = RE_DATA.sub(lambda m: '"./' + gravar(m.group(1)) + '"', t)   # imports aninhados: mesmo diretório
    nome = nome or ('m_' + hashlib.sha1(codigo_b64.encode()).hexdigest()[:12] + '.js')
    open(os.path.join(destino, nome), 'w', encoding='utf-8', newline='').write(t)
    feitos[codigo_b64] = nome
    return nome

p = os.path.join(pasta, 'index.html')
h = open(p, encoding='utf-8').read()
# 1. <script type="module" src="data:..."> do html
n = 0
def troca_tag(m):
    global n; n += 1
    return '<script type="module" src="dados/js/' + gravar(m.group(1), 'pagina_%02d.js' % n) + '"'
h = re.sub(r'<script type="module" src="data:text/javascript;base64,([A-Za-z0-9+/=]+)"', troca_tag, h)
# 2. módulos embutidos (__hcEmbeddedModules): viram endereços absolutos calculados na hora
ROT = '__hcEmbeddedModules='
pos = 0
while True:   # pode haver mais de uma definição
    j = h.find(ROT, pos)
    if j < 0: break
    i = j + len(ROT)
    if h[i] != '{': pos = i; continue
    mods, fim = json.JSONDecoder().raw_decode(h[i:])
    for k, v in mods.items():
        if v.startswith('data:text/javascript;base64,'):
            mods[k] = 'dados/js/' + gravar(v.split(',', 1)[1], 'emb_' + re.sub(r'\W+', '_', k) + '.js')
    novo = '((o)=>{for(const k in o)o[k]=new URL(o[k],document.baseURI).href;return o;})(' + json.dumps(mods, ensure_ascii=False, separators=(',', ':')) + ')'
    # os endereços passam a ser absolutos (import() de dentro de um módulo resolveria relativo ao módulo)
    h = h[:i] + novo + h[i + fim:]; pos = i + len(novo)
for m in re.finditer('data:text/javascript', h): print('SOBROU:', h[max(0, m.start()-150):m.start()+60].replace(chr(10), ' '))
open(p, 'w', encoding='utf-8', newline='').write(h)
print('módulos extraídos:', len(feitos), '· html', round(len(h) / 1e6, 1), 'MB')
