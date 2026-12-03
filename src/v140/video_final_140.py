"""1.4.0 · vídeo final do David no encerramento da campanha + a foto de boas-vindas (N01) da aparência do jogador.
uso como módulo: h = video_final_140.aplicar(h)
Arquivos em v140/video_final/: video_final.mp4 (04_referencias_visuais/Video_final/Video_Final.mp4)
e foto_<fa|fb|fc|ma|mb|mc>.jpg (04_referencias_visuais/foto_boas_vindas_*.png reduzidas a 1280 px).
Ordem: epílogo (cartões) → vídeo (com Pular) → a foto da equipe aparece → clique → tela final de sempre."""
import os, re, base64, hashlib

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, 'video_final')
APAR = ['fa', 'fb', 'fc', 'ma', 'mb', 'mc']


def _chave(b):
    return 'vf' + hashlib.sha1(b).hexdigest()[:14]


JS = r"""
/* [1.4.0] vídeo final do David + foto de boas-vindas (a do jogador, pela aparência escolhida) */
function hcVideoFim(onfim){const K=__HC_VF__;let fechou=false;const sai=()=>{if(fechou)return;fechou=true;try{v.remove();}catch{}try{URL.revokeObjectURL(url);}catch{}hcPausa.liberar('videofim');onfim?.();};
 let url='';try{const b=atob(hcDado(K.video)),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);url=URL.createObjectURL(new Blob([u],{type:'video/mp4'}));}catch(e){onfim?.();return;}
 hcFimCss();hcPausa.pedir('videofim');
 const v=document.createElement('div');v.className='hcvf';
 v.innerHTML='<style>.hcvf{position:fixed;inset:0;z-index:10060;background:#000;display:grid;place-items:center;cursor:pointer}.hcvf video{width:100%;height:100%;object-fit:contain;background:#000}'+
  '.hcvf .hcvf-foto{position:absolute;inset:0;display:grid;place-items:center;background:#000;opacity:0;transition:opacity 1.6s ease}.hcvf .hcvf-foto.on{opacity:1}'+
  '.hcvf .hcvf-foto img{max-width:min(86vw,1100px);max-height:80vh;border-radius:6px;box-shadow:0 18px 60px #0009;transform:rotate(-1.5deg) scale(.96);transition:transform 2.4s ease}.hcvf .hcvf-foto.on img{transform:rotate(-1.5deg) scale(1)}'+
  '.hcvf .hcvf-dica{position:absolute;bottom:22px;left:0;right:0;text-align:center;color:#ffffff99;font:14px/1.4 Lexend,sans-serif;opacity:0;transition:opacity 1s 2.5s}.hcvf .hcvf-foto.on .hcvf-dica{opacity:1}'+
  '.hcvf .hcvf-pular{position:absolute;right:max(18px,env(safe-area-inset-right));bottom:18px;z-index:2;border:1px solid #ffffff55;background:#00000080;color:#fff;border-radius:10px;padding:8px 14px;font:14px Lexend,sans-serif;cursor:pointer}</style>';
 const vid=document.createElement('video');vid.src=url;vid.playsInline=true;vid.setAttribute('playsinline','');vid.preload='auto';vid.volume=.85;
 const pular=document.createElement('button');pular.type='button';pular.className='hcvf-pular';pular.textContent='Pular ⏭';
 let p=null;try{p=JSON.parse(localStorage.getItem('hc-player-profile-v1')||'null');}catch{}const fk=K.fotos[p?.appearanceId];
 const foto=()=>{if(!fk){sai();return;}if(v.querySelector('.hcvf-foto'))return;pular.remove();try{vid.pause();}catch{}
  const f=document.createElement('div');f.className='hcvf-foto';const im=document.createElement('img');im.alt='Foto de boas-vindas: você e a equipe';im.src='data:image/jpeg;base64,'+hcDado(fk);
  const d=document.createElement('div');d.className='hcvf-dica';d.textContent='clique para continuar';f.append(im,d);v.append(f);requestAnimationFrame(()=>requestAnimationFrame(()=>f.classList.add('on')));
  setTimeout(()=>{v.onclick=sai;},1200);};
 vid.onended=foto;vid.onerror=foto;pular.onclick=e=>{e.stopPropagation();foto();};
 v.append(vid,pular);document.body.append(v);
 vid.play().catch(()=>{vid.muted=true;vid.play().catch(foto);});}
"""


def aplicar(h):
    assert 'hcVideoFim' not in h, 'essa build já tem o vídeo final'
    blocos, chaves = [], {'video': None, 'fotos': {}}
    b = open(os.path.join(PASTA, 'video_final.mp4'), 'rb').read()
    chaves['video'] = _chave(b); blocos.append((chaves['video'], b))
    for a in APAR:
        b = open(os.path.join(PASTA, 'foto_' + a + '.jpg'), 'rb').read()
        k = _chave(b); chaves['fotos'][a] = k; blocos.append((k, b))
    # módulo da campanha (fim_campanha.js está dentro dele)
    alvo = None
    for m in re.finditer(r'data:text/javascript;base64,([A-Za-z0-9+/=]{1000,})', h):
        try:
            js = base64.b64decode(m.group(1)).decode('utf-8')
        except Exception:
            continue
        if 'function hcEpilogo(' in js:
            assert alvo is None, 'dois módulos com hcEpilogo'
            alvo = (m, js)
    assert alvo, 'módulo do fim da campanha não encontrado'
    m, js = alvo
    n = js.count('hcEpilogo(()=>endingOffer())')
    assert n == 3, ('chamadas do epílogo', n)
    js = js.replace('hcEpilogo(()=>endingOffer())', 'hcEpilogo(()=>hcVideoFim(()=>endingOffer()))')
    a = 'hcEpilogo(()=>hcPosCreditos())'
    assert js.count(a) == 1, 'rever o final'
    js = js.replace(a, 'hcEpilogo(()=>hcVideoFim(()=>hcPosCreditos()))')
    k = js.index('function hcPosCreditos(')
    import json
    js = js[:k] + JS.replace('__HC_VF__', json.dumps(chaves)) + js[k:]
    h = h[:m.start(1)] + base64.b64encode(js.encode('utf-8')).decode('ascii') + h[m.end(1):]
    # dados no formato do hcDado (o dividir.py leva para os pacotes)
    dados = ''.join('<script type="application/octet-stream" id="hcd-%s">%s</script>' % (k, base64.b64encode(b).decode('ascii')) for k, b in blocos)
    # logo depois do último bloco de dados (o dividir.py exige os blocos todos juntos)
    ult = list(re.finditer(r'<script type="application/octet-stream" id="hcd-[^"]+">[^<]*</script>', h))[-1]
    return h[:ult.end()] + dados + h[ult.end():]
