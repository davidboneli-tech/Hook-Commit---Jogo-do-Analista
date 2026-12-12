"""Aplica as etapas na base (em memória) e confere que nada fora dos trechos tirados usa o que estava neles.
Procura só no código (scripts comuns e módulos), não nos blocos de dados."""
import sys,re,base64
sys.path.insert(0,r'G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte/v141')
import hcmod; hcmod.BRUTO=True
import pente_fino as pf
h=open(sys.argv[1],encoding='latin-1').read()
h=pf.etapa1(h);h=pf.etapa2(h);h=pf.etapa3(h);n0=len(h);h=pf.etapa4(h)
print('etapa 4: bytes a menos',n0-len(h),flush=True)
# código: scripts sem src menores que 3 MB + módulos base64 decodificados
cod=[]
for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>',h,re.S):
    s=m.group(1)
    if len(s)<3_000_000: cod.append(s)
for m in re.finditer(r'data:text/javascript;base64,([A-Za-z0-9+/=]+)',h):
    try: cod.append(base64.b64decode(m.group(1)).decode('latin-1'))
    except Exception: pass
txt='\n'.join(cod)
txt=re.sub(r'[A-Za-z0-9+/=]{2000,}','',txt)  # tira dados embutidos
print('código conferido (MB)',round(len(txt)/1e6,1),flush=True)
defs=set()
for b in pf.REMOVIDOS:
    defs|=set(re.findall(r'function\s+([A-Za-z_$][\w$]*)',b))
    for m in re.finditer(r'\b(?:const|let|var)\s+([^;]*);',b):
        defs|=set(re.findall(r'(?:^|,)\s*([A-Za-z_$][\w$]*)\s*=',m.group(1)))
fica={'marcosBody','sergioBody','computeMarcos','computeSergioRoutine'}
toks={}
for t in re.findall(r'(?<![\w$.])[A-Za-z_$][\w$]*',txt): toks[t]=toks.get(t,0)+1
for d in sorted(defs-fica):
    if toks.get(d): print('AINDA USADO:',d,toks[d])
print('nomes conferidos',len(defs),sorted(defs))
for d in sorted(fica): print('fica',d,toks.get(d,0))
