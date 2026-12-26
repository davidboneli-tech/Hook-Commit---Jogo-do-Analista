"""[1.7.0] Memória do navegador (anotação do teste da 1.6.0: 1,6 GB subindo para 1,8 GB).
1. Imagens, sons, vídeos e os arquivos do Python ficavam como texto base64 em endereços "data:". Agora viram arquivos do
   navegador (blob:) com hcMidia(tipo, chave), e o texto é descartado. Os do Python vão com hcArquivo (o Blob em si).
2. O texto dos modelos trazidos do editor (hc-glb140) sai da página depois de lido.
3. O Python descansa quando o jogador fica 90 s longe do computador e volta a carregar quando ele senta.
A outra metade está em computador_120/enxugar.py: os blocos enormes saem do index.html."""
import re, base64
from hcmod import trocar, editar

MIDIA = re.compile(r'''\(?(?<!\\)(["'])data:((?:image|audio|video)/[a-z0-9.+-]+|application/(?:wasm|zip|octet-stream));base64,\1\s*\+\s*(parent\.)?hcDado\("([^"]+)"\)\)?''')
# mesma coisa no meio de um texto ( src=\"data:...;base64,"+hcDado("k") ): fecha o texto e chama hcMidia
MEIO = re.compile(r'''data:((?:image|audio|video)/[a-z0-9.+-]+);base64,(["'])\s*\+\s*(parent\.)?hcDado\("([^"]+)"\)''')
CRU = re.compile(r'''hcDado\("([^"]+)"\)''')
ANINHADO = re.compile(r'"data:text/javascript;base64,([A-Za-z0-9+/=]+)"')
MODULO = re.compile(r'(<script type="module" src="data:text/javascript;base64,)([A-Za-z0-9+/=]+)(")')
ESTACAO = re.compile(r'(id="hcd-pagina-estacao_de_trabalho">)([A-Za-z0-9+/=]+)(<)')
dec = lambda b: base64.b64decode(b).decode('utf-8')
enc = lambda t: base64.b64encode(t.encode('utf-8')).decode()


def camadas(t, fn):
    def um(m):
        a = dec(m[1]); b = camadas(a, fn)
        return m[0] if a == b else '"data:text/javascript;base64,%s"' % enc(b)
    return fn(ANINHADO.sub(um, t))


def aplicar(h):
    crus, n, r = set(), [0], [0]

    def conta(t):   # chaves lidas também como texto puro: essas não podem ser descartadas
        crus.update(CRU.findall(MEIO.sub('', MIDIA.sub('', t)))); return t

    def troca(t):
        def um(m):
            app = m[2].startswith('application/')
            if app and not m[3]: return m[0]   # só os do Python (página do computador): fetch não lê blob: com o arquivo aberto direto
            n[0] += 1
            p = m[0].startswith('('), m[0].endswith('))')
            u = '%s%s("%s","%s"%s)' % (m[3] or '', 'hcArquivo' if app else 'hcMidia', m[2], m[4], ',1' if m[4] in crus else '')
            return ('(' if p[0] else '') + u + (')' if p[1] else '')

        def dois(m):
            n[0] += 1
            return '%s+%shcMidia("%s","%s"%s)' % (m[2], m[3] or '', m[1], m[4], ',1' if m[4] in crus else '')
        t2 = MEIO.sub(dois, MIDIA.sub(um, t))
        if "p.startsWith('data:')?p:" in t2:   # retrato da seleção de personagem: aceita também o endereço novo
            r[0] += 1; t2 = t2.replace("p.startsWith('data:')?p:", "/^(data|blob):/.test(p)?p:")
        return t2

    def tudo(h, fn):
        for rx in (MODULO, ESTACAO):
            h = rx.sub(lambda m: m[1] + enc(camadas(dec(m[2]), fn)) + m[3], h)
        return camadas(h, fn)
    tudo(h, conta); h = tudo(h, troca)
    assert n[0] > 300 and r[0] == 1, (n, r)
    print('  mídias', n[0], 'também lidas como texto', len(crus & set(re.findall(r'hcMidia\("[^"]+","([^"]+)",1\)', h))))
    h = trocar(h, "globalThis.hcTexto=chave=>{", """const midias=new Map();
 // [1.7.0] mídia vira arquivo do navegador (blob:) e o texto base64 é descartado; guarda=1 mantém o texto
 globalThis.hcArquivo=(tipo,chave,guarda)=>{let q=midias.get(chave);if(q)return q;const t=hcDado(chave);let d;if(Uint8Array.fromBase64)d=Uint8Array.fromBase64(t);else{const b=atob(t);d=new Uint8Array(b.length);for(let i=0;i<b.length;i++)d[i]=b.charCodeAt(i);}
  q=new Blob([d],{type:tipo});midias.set(chave,q);if(!guarda)lidos.delete(chave);return q;};
 const enderecos=new Map();globalThis.hcMidia=(tipo,chave,guarda)=>{let u=enderecos.get(chave);if(!u){u=URL.createObjectURL(hcArquivo(tipo,chave,guarda));enderecos.set(chave,u);midias.delete(chave);}return u;};
 globalThis.hcTexto=chave=>{""", 'hcMidia')
    # 2. modelos do editor: o texto sai da página depois de lido
    h = trocar(h, "{let G={};try{G=JSON.parse(document.getElementById('hc-glb140')?.textContent||'{}');}catch(e){}",
               "{let G={};try{const e=document.getElementById('hc-glb140');G=JSON.parse(e?.textContent||'{}');e?.remove();}catch(e){}", 'glb140')
    # os arquivos do Python vão como Blob para dentro dele (endereço blob: não abre lá com o jogo aberto direto do computador)
    h = trocar(h, "return originalFetch(assets[name]||input,options);", "const q=assets[name];if(q instanceof Blob)return Promise.resolve(new Response(q));return originalFetch(q||input,options);", 'arquivos do Python')
    # 3. Python descansa
    h = trocar(h, "setTimeout(pythonPreaquecer,1500);", """setTimeout(pythonPreaquecer,1500);
// [1.7.0] longe do computador por 90 s, o Python sai da memória; ao sentar de novo, volta a carregar
{let longe=0;setInterval(()=>{let no=true;try{no=parent.document.getElementById('hc-integrated')?.hcTest?.state()?.state==='work';}catch{}
 if(no){longe=0;pythonPreaquecer();return;}
 if(++longe<18||!retailEngine.worker||!retailEngine.ready||retailEngine.busy||retailEngine.pending||execPendente||execEspera.length)return;
 retailEngine.worker.terminate();retailEngine.worker=null;retailEngine.ready=false;},5000);}
""", 'python descansa')
    return h
