"""Divide a build de arquivo único (~280 MB) em uma pasta pronta para publicar (itch.io: até 200 MB por arquivo,
500 MB no total, 1.000 arquivos). Funciona no site e também abrindo o index.html direto do computador.

uso: python dividir.py entrada.html pasta_saida

Saída:
  index.html              o jogo (código), leve
  dados/pNN.js            pacotes com os dados usados na abertura (~16 MB cada, carregados em ordem no <head>)
  dados/npc/<chave>.js    um arquivo por animação/modelo/textura de NPC e de jogador, baixado só quando for usado
Pré-requisito: a entrada já tem a correção de memória (memoria.py), em que o módulo npc-models usa hcFilesSrc."""
import sys, os, re, json, base64, shutil
src, saida = sys.argv[1:3]
h = open(src, encoding='utf-8').read()

# ---- 1. blocos de dados (todos contíguos no começo do <head>)
RE_B = re.compile(r'<script type="application/octet-stream" id="hcd-([^"]+)">([^<]*)</script>')
blocos = list(RE_B.finditer(h))
ini, fim = blocos[0].start(), blocos[-1].end()
assert RE_B.sub('', h[ini:fim]).strip() == '', 'há algo entre os blocos de dados'
dados = {m.group(1): m.group(2) for m in blocos}
print('blocos', len(dados))

# ---- 2. módulo npc-models: chaves que viram arquivos sob demanda + carregador preguiçoso
ROT = '__hcEmbeddedModules='
i = h.index(ROT) + len(ROT)
mods, fmod = json.JSONDecoder().raw_decode(h[i:])
pre, b64 = mods['game/npc-models.mjs'].split(',', 1)
t = base64.b64decode(b64).decode('utf-8')
assert 'const hcFilesSrc={' in t, 'rode memoria.py antes'
src_tab = t[t.index('const hcFilesSrc={'):t.index('};', t.index('const hcFilesSrc={')) + 2]
chaves_npc = re.findall(r'"/game/npcs/[^"]+":\["[^"]+","([0-9a-f]+)"\]', src_tab)
print('arquivos de NPC/jogador sob demanda', len(chaves_npc))
a = t.index('/* [memória] cada arquivo vira binário (Blob)')
b = t.index('function hcFilesLiberar(p){const s=hcFilesSrc[p];if(s?.url){URL.revokeObjectURL(s.url);s.url=null;}}') + len('function hcFilesLiberar(p){const s=hcFilesSrc[p];if(s?.url){URL.revokeObjectURL(s.url);s.url=null;}}')
CARREGADOR = r"""/* [publicação] cada arquivo de NPC/jogador fica em dados/npc/<chave>.js e só é baixado quando o jogo precisa.
   Funciona no site e abrindo o index.html direto do computador (script injetado, sem fetch de arquivo local). */
const hcPend=new Map();
globalThis.__hcA=(k,v)=>{const p=hcPend.get(k);if(p){p.ok(v);}};
function hcBaixar(k){let p=hcPend.get(k);if(p)return p.prom;p={};p.prom=new Promise((ok,erro)=>{p.ok=v=>{hcPend.delete(k);ok(v);};p.erro=e=>{hcPend.delete(k);erro(e);};});hcPend.set(k,p);
 const s=document.createElement('script');s.src='dados/npc/'+k+'.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();p.erro(Error('Arquivo do personagem não encontrado: '+k));};document.head.append(s);return p.prom;}
async function hcBlob(caminho){const s=hcFilesSrc[caminho];if(!s)throw Error('Arquivo desconhecido: '+caminho);const t=await hcBaixar(s[1]),b=atob(t),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new Blob([u],{type:s[0]});}
async function hcFetch(caminho){return new Response(await hcBlob(caminho));}
async function hcUrl(caminho){return URL.createObjectURL(await hcBlob(caminho));}
function hcFilesLiberar(){}"""
t = t[:a] + CARREGADOR + t[b:]
TROCAS = [
    ("fetch(hcFiles[base+manifestFile],{cache:'no-store'})", "hcFetch(base+manifestFile)"),
    ('fetch(hcFiles[dir+"model.json"])', 'hcFetch(dir+"model.json")'),
    ('fetch(hcFiles[dir+c.file])', 'hcFetch(dir+c.file)'),
    ('onReady(item.name,actor,hcFiles[dir+"texture.jpg"])', 'onReady(item.name,actor,await hcUrl(dir+"texture.jpg"))'),
]
for x, y in TROCAS:
    assert t.count(x) == 1, (t.count(x), x)
    t = t.replace(x, y)
assert 'hcFiles[' not in t, re.findall(r'.{60}hcFiles\[.{60}', t)
mods['game/npc-models.mjs'] = pre + ',' + base64.b64encode(t.encode('utf-8')).decode()
h = h[:i] + json.dumps(mods, ensure_ascii=False, separators=(',', ':')) + h[i + fmod:]

# ---- 3. hcDado lê do pacote carregado (não mais de blocos na página)
A = "const el=document.getElementById('hcd-'+chave);if(!el)throw Error('Dado ausente: '+chave);v=el.textContent;lidos.set(chave,v);el.remove();"
assert h.count(A) == 1
h = h.replace(A, "v=globalThis.__hcPacote[chave];if(v===undefined)throw Error('Dado ausente: '+chave);lidos.set(chave,v);delete globalThis.__hcPacote[chave];")

# ---- 4. pacotes de dados e arquivos de NPC
if os.path.exists(saida): shutil.rmtree(saida)
os.makedirs(os.path.join(saida, 'dados', 'npc'))
sem_jog = os.environ.get('HC_SEM_JOGADORES') == '1'   # editor: não precisa dos modelos dos jogadores
caminho_de = dict((k, p) for p, k in re.findall(r'"(/game/npcs/[^"]+)":\["[^"]+","([0-9a-f]+)"\]', src_tab))
for k in chaves_npc:
    if sem_jog and ('/player-' in caminho_de.get(k, '') or caminho_de.get(k, '').endswith('players.json')):
        dados.pop(k); continue
    open(os.path.join(saida, 'dados', 'npc', k + '.js'), 'w', encoding='ascii', newline='').write('__hcA("%s","%s");' % (k, dados.pop(k)))
pacotes, atual, tam = [], {}, 0
for k, v in dados.items():
    if atual and tam + len(v) > 16_000_000:
        pacotes.append(atual); atual, tam = {}, 0
    atual[k] = v; tam += len(v)
if atual: pacotes.append(atual)
tags = ['<script>globalThis.__hcPacote={};globalThis.__hcP=o=>Object.assign(globalThis.__hcPacote,o);</script>']
for n, p in enumerate(pacotes, 1):
    nome = 'p%02d.js' % n
    open(os.path.join(saida, 'dados', nome), 'w', encoding='ascii', newline='').write('__hcP(' + json.dumps(p, separators=(',', ':')) + ');')
    tags.append('<script src="dados/%s"></script>' % nome)
# [1.4.1] itens 4/20: depois de lidos, as etiquetas dos pacotes saem da página. Com elas, o navegador guardava
# o texto dos 8 pacotes (~150 MB) até fechar o jogo; sem elas, vira cache que ele mesmo descarta (medido: -57 MB na hora).
tags.append('<script>document.querySelectorAll(\'script[src^="dados/p"]\').forEach(s=>s.remove());</script>')
h = h[:ini] + '\n'.join(tags) + '\n' + h[fim:]
open(os.path.join(saida, 'index.html'), 'w', encoding='utf-8', newline='').write(h)
tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(saida) for f in fs)
maior = max(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(saida) for f in fs)
narq = sum(len(fs) for _, _, fs in os.walk(saida))
print(f'index.html {len(h)/1e6:.1f} MB · pacotes {len(pacotes)} · arquivos {narq} · total {tot/1e6:.0f} MB · maior arquivo {maior/1e6:.1f} MB')
