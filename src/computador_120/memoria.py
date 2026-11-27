"""Correção de memória (David: jogo passando de 1,4 GB). Mexe no módulo game/npc-models.mjs e numa linha do motor.
uso: python memoria.py entrada.html saida.html

Antes: todas as animações de todos os NPCs ficavam abertas (≈410 MB) e o texto base64 delas ficava em 2 cópias (≈370 MB).
Depois:
 1. o base64 vira binário (Blob) uma única vez e o texto é descartado; o original das animações fixas é liberado depois de aberto;
 2. só 'typing', 'idle' e 'walk' ficam sempre abertas; as outras abrem quando o NPC vai usar e saem quando passam de 80 MB juntas;
 3. a lista de movimentos de cada NPC (people().clips) conta também os que ainda não foram abertos."""
import sys, re, json, base64
src, dst = sys.argv[1:3]
h = open(src, encoding='utf-8').read()

ROTULO = '__hcEmbeddedModules='
i = h.index(ROTULO) + len(ROTULO)
mods, fim = json.JSONDecoder().raw_decode(h[i:])
pre, b64 = mods['game/npc-models.mjs'].split(',', 1)
t = base64.b64decode(b64).decode('utf-8')

# 1. hcFiles: tabela [tipo, chave] + Proxy que entrega URL de Blob (e pode liberar)
n0 = t.count('hcDado(')
t, n = re.subn(r'"(/game/npcs/[^"]+)":\("data:([^;]+);base64,"\+hcDado\("([0-9a-f]+)"\)\)', r'"\1":["\2","\3"]', t)
assert n == n0 and n > 100, (n, n0)
assert t.count('const hcFiles={') == 1
t = t.replace('const hcFiles={', 'const hcFilesSrc={', 1)
k = t.index('};', t.index('const hcFilesSrc={')) + 2
PROXY = r"""
/* [memória] cada arquivo vira binário (Blob) uma única vez; o texto base64 é descartado.
   hcFilesLiberar(caminho) apaga o binário de um arquivo que não vai mais ser lido. */
function hcLerUmaVez(k){const el=document.getElementById('hcd-'+k);if(el){const v=el.textContent;el.remove();return v;}return hcDado(k);}
for(const s of Object.values(hcFilesSrc)){const b=atob(hcLerUmaVez(s[1])),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);s.url=URL.createObjectURL(new Blob([u],{type:s[0]}));}
const hcFiles=new Proxy({},{get(_,p){return hcFilesSrc[p]?.url;}});
function hcFilesLiberar(p){const s=hcFilesSrc[p];if(s?.url){URL.revokeObjectURL(s.url);s.url=null;}}
"""
t = t[:k] + PROXY + t[k:]

# 2. sob demanda: tudo menos typing/idle/walk; limite por tamanho (80 MB) em vez de 8 movimentos
A = "const SOB_DEMANDA={ids:new Set(['drink_pe','celular_pe','xerox','procurar','botao']),fila:[],"
assert t.count(A) == 1
t = t.replace(A, "const FIXAS=new Set(['typing','idle','walk']);   /* [memória] só estas ficam sempre abertas */\nconst SOB_DEMANDA={ids:{has:id=>!FIXAS.has(id)},fila:[],limite:80e6,")
A = "  while(this.fila.length>8){const v=this.fila.shift();if(v.actor.emUso?.()!==v.id)delete v.clips[v.id];else this.fila.push(v);if(this.fila.every(q=>q.actor.emUso?.()===q.id))break;}}};"
assert t.count(A) == 1
t = t.replace(A, "  const tam=()=>this.fila.reduce((s,q)=>s+(q.clips[q.id]?.values?.byteLength||0),0);\n  while(this.fila.length>1&&tam()>this.limite){const v=this.fila.shift();if(v.actor.emUso?.()!==v.id)delete v.clips[v.id];else this.fila.push(v);if(this.fila.every(q=>q.actor.emUso?.()===q.id))break;}}};")
# animações fixas: depois de abertas, o binário de origem é liberado (nunca são recarregadas)
A = "for(let i=stride;i<values.length;i++)values[i]+=values[i-stride];clips[id]={...c,values};}"
assert t.count(A) == 1
t = t.replace(A, "for(let i=stride;i<values.length;i++)values[i]+=values[i-stride];clips[id]={...c,values};if(FIXAS.has(id))hcFilesLiberar(dir+c.file);}")
A = "const meta=await r.json(),clips={};"
assert t.count(A) == 1
t = t.replace(A, "const meta=await r.json(),clips={};hcFilesLiberar(dir+'model.json');")

# a mistura (sentar/levantar) também pede o movimento, se ainda não estiver aberto
A = "if(!clips[clip]&&this_carregar)this_carregar(clip);"
assert t.count(A) == 1
t = t.replace(A, "if(!clips[clip]&&this_carregar)this_carregar(clip);if(mistura&&!clips[mistura.clip]&&this_carregar)this_carregar(mistura.clip);")

mods['game/npc-models.mjs'] = pre + ',' + base64.b64encode(t.encode('utf-8')).decode()
novo = json.dumps(mods, ensure_ascii=False, separators=(',', ':'))
h = h[:i] + novo + h[i + fim:]

# 3. motor: a lista de movimentos de cada NPC vem do catálogo (meta.clips), não só dos já abertos
A = "clips:Object.keys(importedNpcModels.get(n.name)?.clips||{})"
assert h.count(A) == 1, h.count(A)
h = h.replace(A, "clips:Object.keys(importedNpcModels.get(n.name)?.meta?.clips||importedNpcModels.get(n.name)?.clips||{})")
open(dst, 'w', encoding='utf-8', newline='').write(h)
print('ok', len(h))
