"""Versão pública (para a turma do David jogar): sem editor, sem atalho de teste, e correções rápidas do teste da 1.2.1.
uso: python publico.py entrada.html saida.html   (entrada = build de arquivo único já com memoria.py)
Depois: python dividir.py saida.html pasta_publicacao"""
import sys, re, json, base64
src, dst = sys.argv[1:3]
h = open(src, encoding='utf-8').read()

def troca(texto, a, b, n=1, nome=''):
    c = texto.count(a); assert c == n, (nome, c, a[:90]); return texto.replace(a, b)

def mods_de_campanha(h, fn):
    """aplica fn(texto) em cada <script type=module src=data:...> e devolve o html"""
    partes = []; ult = 0
    for m in re.finditer(r'<script type="module" src="data:text/javascript;base64,([^"]+)"', h):
        t = base64.b64decode(m.group(1)).decode('utf-8'); t2 = fn(t)
        if t2 != t:
            partes.append(h[ult:m.start(1)]); partes.append(base64.b64encode(t2.encode('utf-8')).decode()); ult = m.end(1)
    partes.append(h[ult:]); return ''.join(partes)

# ---- 1. editor fora: o modo de edição não abre e o botão some
h = troca(h, 'function setEdit(on){', 'function setEdit(on){if(on)return;   /* [público] editor fora do jogo (vai para um editor separado) */', nome='setEdit')
h = troca(h, "editToggle.textContent='⚒ Editar escritório';root.querySelector('.hc-controls').append(editToggle);",
          "editToggle.textContent='⚒ Editar escritório';root.querySelector('.hc-controls').append(editToggle);editToggle.style.setProperty('display','none','important');   /* [público] botão do editor escondido */", nome='botão editor')
# ---- 2. atalho T (teste de animações) fora
h = troca(h, "if(e.key!=='t'&&e.key!=='T')return;", "return;   /* [público] atalho T de teste desligado */", nome='atalho T')
# ---- 3. mouse animado da Helena e do Marcos fora (as mesas já têm mouse no cenário)
h, n = re.subn(r"transformNpc\(npc,npc\.mouseMesh,6\);\s*draw\('npc-mouse-'\+actor\.meta\.id,npc\.mouseMesh\);return true;",
          "if(npc.name!=='Helena'&&npc.name!=='Marcos'){transformNpc(npc,npc.mouseMesh,6);draw('npc-mouse-'+actor.meta.id,npc.mouseMesh);}return true;   /* [público] sem mouse animado na Helena e no Marcos */", h)
assert n == 1 or (n == 0 and 'hcMouseEmbutido' in h), ('mouse', n)   # 1.4.0: o embutidos_motor já tira esse mouse
# ---- 4. Renata: "Recursos Humanos" (código, módulos e a página do computador)
h = h.replace('Pessoas e desenvolvimento', 'Recursos Humanos')

def campanha(t):
    if "d.append(button('Ouvir aviso',()=>tone('alarm')));" in t:
        t = troca(t, "d.append(button('Ouvir aviso',()=>tone('alarm')));", '', nome='ouvir aviso')
        t = re.sub(r"d\.append\(el\('p','Sons do escritório:[^']*'\)\);", '', t, count=1)
    A = "/* saves antigos: música liga em 30% uma vez; depois vale o que o jogador escolher */"
    if A in t:
        t = t.replace(A, A + "\nif(state.audio&&!state.audio.metade){state.audio.effects=(state.audio.effects??.5)/2;state.audio.ambient=(state.audio.ambient??.35)/2;state.audio.music=(state.audio.music??.3)/2;state.audio.metade=true;try{root.hcSom?.volumes({efeitos:state.audio.effects,ambiente:state.audio.ambient});}catch{}}   /* [público] o som começa pela metade (uma vez; depois vale a escolha do jogador) */", 1)
    if 'Pessoas e desenvolvimento' in t: t = t.replace('Pessoas e desenvolvimento', 'Recursos Humanos')
    return t
h = mods_de_campanha(h, campanha)
assert "Ouvir aviso" not in ''.join(base64.b64decode(m.group(1)).decode('utf-8', 'replace') for m in re.finditer(r'<script type="module" src="data:text/javascript;base64,([^"]+)"', h)), 'Ouvir aviso ainda está'

# módulos embutidos (player-selection etc.) e a página do computador
i = h.index('__hcEmbeddedModules=') + len('__hcEmbeddedModules=')
mods, fim = json.JSONDecoder().raw_decode(h[i:])
for k, v in mods.items():
    pre, b = v.split(',', 1); t = base64.b64decode(b).decode('utf-8')
    if 'Pessoas e desenvolvimento' in t: mods[k] = pre + ',' + base64.b64encode(t.replace('Pessoas e desenvolvimento', 'Recursos Humanos').encode('utf-8')).decode()
h = h[:i] + json.dumps(mods, ensure_ascii=False, separators=(',', ':')) + h[i + fim:]
m = re.search(r'(id="hcd-pagina-estacao_de_trabalho">)([^<]*)(<)', h)
est = base64.b64decode(m.group(2)).decode('utf-8').replace('Pessoas e desenvolvimento', 'Recursos Humanos')
# ---- 5. computador cabe na tela em 100% (ajusta o tamanho conforme a janela do navegador)
# [1.4.1] letra um ponto maior (David, teste da 1.4.0): a conta usa 1430×807 em vez de 1560×880 (+9%)
ZOOM = "\n/* [público] o computador se ajusta à tela (antes precisava do zoom do Chrome em 90%) */\n(()=>{const z=()=>{const f=Math.max(.68,Math.min(1,innerWidth/1430,innerHeight/807));document.documentElement.style.zoom=f;};z();addEventListener('resize',z);})();\n"
k = est.rfind('</body>'); est = est[:k] + '<script>' + ZOOM + '</script>' + est[k:]
h = h[:m.start(2)] + base64.b64encode(est.encode('utf-8')).decode() + h[m.end(2):]

# ---- 6. CSS de fora: botão do editor some; "×" da Agenda (e dos outros diálogos) alinhado
CSS = ('<style id="hc-publico">#hc-edit-toggle,.hc-edit{display:none!important}'
       '.hc-save-head{align-items:center!important}.hc-save-head>button[aria-label^="Fechar"]{width:38px!important;height:38px!important;min-width:0!important;padding:0!important;display:grid!important;place-items:center!important;font-size:22px!important;line-height:1!important;align-self:center!important;margin:0!important}</style>')
assert h.count('</head>') == 1
h = h.replace('</head>', CSS + '</head>')
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h))
