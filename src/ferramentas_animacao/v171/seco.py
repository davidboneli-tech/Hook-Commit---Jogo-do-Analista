# ensaio das trocas sem os blocos de dados (segundos em vez de minutos) + conferência de sintaxe
import sys,os,re,base64,subprocess
F=r'G:/Meu Drive/02_projetos_e_aplicativos/jogo_do_analista/11_codigo_fonte/'
for i,p in enumerate(('v171','v170','v160','v141','proxima_versao')):sys.path.insert(i,F+p)
import hcmod;hcmod.BRUTO=True
import movimentos_171 as m,jogador_171,abertura_171,cenario_171,conteudo_171
h=open('sem_dados.html',encoding='latin-1').read();e0=open('estacao.html',encoding='latin-1').read();h=h.replace('</body>',e0+'</body>',1) if '</body>' in h else h+e0;print(len(h),'npc-models' in h)
def so_motor(h):
    i=h.find(m.MOD)
    if i<0:m.motor_modelos(open('npcmodels.mjs',encoding='utf-8').read());return h
    i+=len(m.MOD);j=h.index('"',i);return h[:i]+base64.b64encode(m.motor_modelos(base64.b64decode(h[i:j]).decode()).encode()).decode()+h[j:]
m.clipes=so_motor
for n,x in (('mov',m),('jog',jogador_171),('abe',abertura_171),('con',conteudo_171)):
    h=x.aplicar(h);print('ok',n,flush=True)
open('seco.html','w',encoding='latin-1',newline='').write(h)
# sintaxe
A=re.compile(r'"?data:text/javascript;base64,([A-Za-z0-9+/=]{200,})"?');n=0
def anda(t):
    global n
    for x in A.finditer(t):
        c=base64.b64decode(x.group(1)).decode('utf-8','replace');n+=1;open(f'sx/{n}.mjs','w',encoding='utf-8').write(c);anda(c)
os.makedirs('sx',exist_ok=True);anda(h)
for x in re.finditer(r'<script(?![^>]*(?:src=|application/|importmap))[^>]*>(.*?)</script>',h,re.S):
    if len(x.group(1))>2000:n+=1;open(f'sx/{n}.mjs','w',encoding='utf-8').write(x.group(1).encode('latin-1').decode('utf-8','replace'))
print(n,'arquivos')
