"""1.4.0 · correções do jogo (lista_build_1.4.0.md). uso como módulo: h = correcoes_140.aplicar(h)
  1.6  fim do dia escurecendo: às 17h o ambiente vai a 88% em ~2,5 min reais (curva suave); de manhã volta claro
  3.1  player Feminino C com escala 0,99
  3.2  player não atravessa a Lourdes nem o carrinho de limpeza (também com ela andando)
  3.5  banheiro pelo sexo certo de cada NPC (a Bianca, "Apoio 2", estava marcada como homem e o Caio, "Apoio 1", como mulher)
  3.6  banheiro sempre no próprio andar (o Sr. Arnaldo usa o dele no 2º; a Lúcia, o feminino do 2º)
  4.4  música ambiente sem engasgo na emenda do loop (o fim do arquivo é misturado com o começo, 1,5 s)
  save tela de save menor (~480 px), sem cabeçalho fixo, "baixar cópia" desmarcado, sem aviso do Drive,
       sem o bloco antigo do espaço 5 e com "🗑 Apagar todos os saves" (o formato do save não muda)
  5.6  aviso "🔒 Depósito: trancado" ao clicar dentro da sala do sênior ainda fechada
  3.7  o ponto "em pé ao lado da mesa" não pode ficar do outro lado de uma parede (o Roberto entrava na sala atravessando)
  3.3  Caio ("Apoio 1") sentado 5 cm mais alto e 3 cm mais para trás: as mãos ficam em cima do teclado, não dentro da mesa
  3.4  celular na orelha: o aparelho fica entre a mão e a orelha (antes ficava 7 cm abaixo da mão, no ombro; Diego, Eduardo...)
  4.1  memória: a malha original de cada móvel do catálogo é a mesma do catálogo (antes era copiada para cada peça; ~36 MB a menos)
  3.8  NPCs desviam para o lado de quem está parado ou vindo de frente; dois não vão ao mesmo lugar (bebedouro) ao mesmo tempo
Cada troca confere quantas vezes o trecho aparece e para se não bater."""


def _troca(h, a, b, nome, n=1):
    c = h.count(a)
    assert c == n, (nome, c, a[:90])
    return h.replace(a, b)


JS_JOGO = r"""
/* [1.4.0] 3.1 escala por jogador (1 = tamanho do modelo) */
const HC_PLAYER_ESCALA={fc:.99};
function hcPlayerAparencia(k){const id=/^player-([a-z]+)-/.exec(k||'')?.[1],e=HC_PLAYER_ESCALA[id];return e?{height:e,width:e,depth:e}:undefined;}
/* [1.4.0] 3.2 a player não entra na Lourdes nem no carrinho (se já estiver encostada, pode sair) */
function hcBarreiraLimpeza(x,z){let r;try{r=rotinaDiarista;}catch{return false;}if(!r?.walker||editState.on)return false;   /* try: a rotina é declarada depois */
 const w=r.walker.anchor,dentro=(px,pz)=>{if((r.andar||0)===currentFloor&&w&&Math.hypot(px-w.x,pz-w.z)<.5)return true;const c=r.carrinho;
  if(c&&(c.andar||0)===currentFloor){const fx=Math.sin(c.ang||0),fz=Math.cos(c.ang||0),dx=px-c.x,dz=pz-c.z,a=dx*fx+dz*fz,b=-dx*fz+dz*fx;if(Math.abs(a)<.45+radius&&Math.abs(b)<.28+radius)return true;}return false;};
 return dentro(x,z)&&!dentro(pos.x,pos.z);}
/* [1.4.0] 5.6 clicou dentro do depósito (sala do sênior) ainda trancado */
let hcAvisoTrancadoT=0;
function hcAvisoTrancado(p){if(!salaFechada||currentFloor!==1||!p||!(p.x<4.25&&p.z<4.7))return;const t=performance.now();if(t-hcAvisoTrancadoT<2500)return;hcAvisoTrancadoT=t;
 let el=document.getElementById('hc-aviso-trancado');if(!el){el=document.createElement('div');el.id='hc-aviso-trancado';el.className='hc-shift-notice';el.setAttribute('role','status');document.body.appendChild(el);}
 el.textContent='🔒 Depósito: trancado';el.hidden=false;clearTimeout(hcAvisoTrancado.t);hcAvisoTrancado.t=setTimeout(()=>{el.hidden=true;},2200);}
/* [1.4.0] 4.4 loop sem emenda: os últimos X segundos entram misturados (potência constante) no começo; o loop fica X mais curto */
const HC_SEM_EMENDA=new Set(['ambiente','servidor']);
function hcSemEmenda(c,a){try{const L=a.length,X=Math.floor(Math.min(1.5,a.duration*.1)*a.sampleRate);if(a.duration<4||X<64)return a;
 const b=c.createBuffer(a.numberOfChannels,L-X,a.sampleRate);for(let ch=0;ch<a.numberOfChannels;ch++){const d=a.getChannelData(ch),o=b.getChannelData(ch);o.set(d.subarray(0,L-X));
  for(let j=0;j<X;j++){const t=j/X;o[j]=d[j]*Math.sin(t*Math.PI/2)+d[L-X+j]*Math.cos(t*Math.PI/2);}}return b;}catch(e){return a;}}
/* [1.4.0] 3.7 a reta entre dois pontos passa por dentro de uma parede do andar atual? */
function hcCruzaParede(a,b){const W=(FLOORS[currentFloor]?.pieces||[]).filter(p=>!p.deleted&&p.isWall).map(curBox),n=Math.max(2,Math.ceil(Math.hypot(b.x-a.x,b.z-a.z)/.04));
 for(let i=0;i<=n;i++){const t=i/n,x=a.x+(b.x-a.x)*t,z=a.z+(b.z-a.z)*t;for(const w of W)if(x>w[0]&&x<w[2]&&z>w[1]&&z<w[3])return true;}return false;}
/* [1.4.0] 3.8 desvio: alguém parado ou vindo de frente perto → passo para o lado (cada um para a sua direita, como no corredor) */
function hcDesvioMarca(w,ox,oz,dist,fx,fz){if(dist>WALK.folga+.35||w.clock<(w.desvioFalhou||0))return;if((ox*fx+oz*fz)/(dist||1)<.5)return;
 if(!(w.desvio&&w.clock<w.desvio.ate)){const lat=ox*fz-oz*fx,o={x:w.anchor.x+ox,z:w.anchor.z+oz};const memo=w.cedeMemo&&w.clock-w.cedeMemo.t<3?w.cedeMemo:null;w.desvio={lado:lat>.08?-1:1,t0:memo?memo.t0:w.clock,cede:memo?memo.v:(w.anchor.x*7.31+w.anchor.z)>(o.x*7.31+o.z)};}
 w.cedeMemo={v:w.desvio.cede,t0:w.desvio.t0,t:w.clock};   /* quem cede continua cedendo enquanto o encontro dura */
 w.desvio.ate=w.clock+.6;}
function hcDesvioPasso(w,ux,uz,move){const D=w.desvio;if(!D||w.clock>=D.ate)return null;const pessoas=walkerPeople(w),livre=q=>!pessoas.some(p=>Math.hypot(p.x-q.x,p.z-q.z)<.42);
 for(const lado of [D.lado,-D.lado]){let vx=ux+lado*uz,vz=uz-lado*ux;const m=Math.hypot(vx,vz);vx/=m;vz/=m;
  const q={x:w.anchor.x+vx*move,z:w.anchor.z+vz*move},longe={x:w.anchor.x+vx*.35,z:w.anchor.z+vz*.35};
  if(clear(w.anchor,longe,'office')&&clear(w.anchor,q,'office')&&livre(q)){D.lado=lado;return q;}}
 /* sem espaço do lado: um cede (recua até ter espaço) e o outro espera; até 6 s, depois segue como antes */
 if(w.clock-D.t0<6){if(D.cede){const q={x:w.anchor.x-ux*move,z:w.anchor.z-uz*move},longe={x:w.anchor.x-ux*.3,z:w.anchor.z-uz*.3};if(clear(w.anchor,longe,'office')&&clear(w.anchor,q,'office')&&livre(q))return q;}
  return {x:w.anchor.x,z:w.anchor.z};}
 w.desvio=null;w.desvioFalhou=w.clock+1.5;return null;}
/* [1.4.0] 3.4 celular no ouvido: entre a mão e a orelha, centrado (antes: 7 cm abaixo da mão, caía no ombro) */
function hcCelularPos(m,h,base){if(!hcCelularPos.alt){let a=1e9,b=-1e9;for(let i=1;i<base.length;i+=6){a=Math.min(a,base[i]);b=Math.max(b,base[i]);}hcCelularPos.alt=Math.max(.02,b-a);hcCelularPos.y0=a;}
 if(!h)return {x:m.x,y:m.y-.07,z:m.z};const ex=h.x,ey=h.y+.05,ez=h.z;if(Math.hypot(m.x-ex,m.y-ey,m.z-ez)>.32)return {x:m.x,y:m.y-.07,z:m.z};   /* mão longe da cabeça (olhando a tela): como antes */
 const k=.3;return {x:m.x+(ex-m.x)*k,y:m.y+(ey-m.y)*k-(hcCelularPos.y0+hcCelularPos.alt/2),z:m.z+(ez-m.z)*k};}
"""

JS_ESCURECER = r"""<script id="hc-fim-do-dia">
/* [1.4.0] 1.6 fim do dia: às 17h (relógio do jogo) o ambiente escurece ~12% em ~2,5 min reais, com curva suave.
   As luzes do estúdio de luz não mudam e se destacam. De manhã (antes das 12h) volta claro na hora. */
(()=>{const ESCURO=.12,SEG=150;let u=0,ult=performance.now(),dono=false;
 setInterval(()=>{const agora=performance.now(),dt=Math.min(2,(agora-ult)/1000);ult=agora;
  if(document.querySelector('#hce-lz:not([hidden])')){dono=false;return;}   /* estúdio de luz aberto: ele manda no escuro */
  const m=/(\d{1,2}):(\d{2})/.exec(document.querySelector('#hc-integrated .hc-clock-digits')?.textContent||'');if(!m)return;
  const min=+m[1]*60+ +m[2];
  if(min<12*60)u=0;else if(min>=17*60)u=Math.min(1,u+dt/SEG);else u=Math.max(0,u-dt/SEG);
  const s=u*u*(3-2*u),v=1-ESCURO*s;
  if(u>0||dono){globalThis.__hcAmbiente=v;dono=u>0;}},250);
})();
</script>
"""

SAVE_APAGAR = r"""
// [1.4.0] apagar todos os saves deste navegador (espaços 1 a 5 e autosave), com confirmação na própria tela
const apagarBt=document.createElement('button');apagarBt.id='hc-apagar-saves';apagarBt.type='button';apagarBt.textContent='🗑 Apagar todos os saves';
apagarBt.onclick=()=>{if(busy)return;if(!db){say(dbError||'Saves locais indisponíveis.');return;}pending={kind:'apagar'};const box=$('hc-save-confirm');box.replaceChildren();box.hidden=false;
 const p=document.createElement('p');p.textContent='Apagar todos os saves deste navegador (espaços 1 a 5 e o autosave)? Não dá para desfazer. A partida aberta agora continua.';
 const yes=document.createElement('button');yes.textContent='Apagar tudo';yes.onclick=async()=>{pending=null;box.hidden=true;busy=true;renderSlots();
  try{await new Promise((ok,erro)=>{const tx=db.transaction(['slots','automatic'],'readwrite');tx.objectStore('slots').clear();tx.objectStore('automatic').clear();tx.oncomplete=()=>ok();tx.onerror=tx.onabort=()=>erro(tx.error||Error('Não foi possível apagar os saves.'));});say('Todos os saves deste navegador foram apagados.');}
  catch(e){say(e.message);}finally{busy=false;await refresh();}};
 const no=document.createElement('button');no.textContent='Cancelar';no.onclick=()=>{pending=null;box.hidden=true;};box.append(p,yes,no);no.focus();};
dialog.querySelector('.hc-save-tools').append(apagarBt);
"""

SAVE_CSS = r"""<style id="hc-save140">
/* [1.4.0] tela de save menor: cabe sem rolar, cabeçalho não fixo */
html body .hc-save-dialog:not(.hc-agenda-dialog){width:min(480px,calc(100vw - 24px))!important;font-size:13px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-head{position:static!important;padding:12px 16px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-head h2{font-size:19px!important;margin:0!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-head p{font-size:12px!important;margin:2px 0 0!important;min-height:0!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) #hc-save-close{width:34px!important;height:34px!important;min-height:34px!important;padding:0!important;font-size:18px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-content{padding:10px 16px 14px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-hint{font-size:12px!important;line-height:1.45!important;margin:0 0 8px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) #hc-save-slots{gap:6px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-slot{flex-direction:row!important;align-items:center!important;padding:7px 10px!important;gap:8px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-slot strong{font-size:13px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-slot small{font-size:11.5px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-slot span{font-size:10.5px!important;margin-top:1px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-slot>div:last-child{display:flex!important;gap:5px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) button{min-height:32px!important;padding:0 10px!important;font-size:12.5px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) select{min-height:32px!important;font-size:12.5px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-check,html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-import-target{font-size:12.5px!important;margin:10px 0 8px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hc-save-tools{gap:6px!important;margin-bottom:8px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hcj-titulo-backup{font-size:14px!important;margin:12px 0 6px!important;padding-top:10px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) .hcj-nova{margin-top:10px!important;padding-top:10px!important;font-size:12.5px!important;gap:10px!important}
html body .hc-save-dialog:not(.hc-agenda-dialog) #hc-save-confirm{padding:9px 10px!important;margin-top:8px!important;font-size:12.5px!important}
html body .hc-save-dialog #hc-apagar-saves{border-color:#C9897A!important;color:#8E3B2A!important}
</style>
"""


def _save(h):
    import re, base64
    pad = re.compile(r'<script type="module" src="data:text/javascript;base64,([A-Za-z0-9+/=]+)"')
    alvo = None
    for m in pad.finditer(h):
        if len(m.group(1)) < 40000:
            continue
        js = base64.b64decode(m.group(1)).decode('utf-8')
        if 'Drive ainda não conectado' in js and 'hc-save-dialog' in js:
            assert alvo is None, 'dois módulos de save'
            alvo = (m, js)
    assert alvo, 'módulo do save não encontrado'
    m, js = alvo
    js = _troca(js, 'Quatro espaços manuais e um autosave a cada 2 horas do jogo. Gravados neste aparelho; Drive ainda não conectado.',
                'Quatro espaços manuais e um autosave a cada 2 horas do jogo, gravados neste navegador.', 'save: aviso do Drive')
    js = _troca(js, '<input type="checkbox" id="hc-save-download" checked>', '<input type="checkbox" id="hc-save-download">', 'save: baixar cópia')
    js = _troca(js, "archive.hidden=!preservedSaves.length;\n if(preservedSaves.length){", "archive.hidden=true;\n if(false){", 'save: bloco antigo do espaço 5')
    js = _troca(js, "restartButton.addEventListener('click',askRestart);", "restartButton.addEventListener('click',askRestart);" + SAVE_APAGAR, 'save: apagar todos')
    novo = base64.b64encode(js.encode('utf-8')).decode('ascii')
    h = h[:m.start(1)] + novo + h[m.end(1):]
    k = h.rfind('</body>')
    return h[:k] + SAVE_CSS + h[k:]


def aplicar(h):
    assert 'hcBarreiraLimpeza' not in h, 'essa build já tem as correções da 1.4.0'
    # código junto do resto do jogo (mesmo escopo de rotinaDiarista, salaFechada, pos, radius)
    k = h.index('function freeNoObs(x,z,who=')
    h = h[:k] + JS_JOGO + h[k:]
    # 3.2 + barreira
    h = _troca(h, "function freeNoObs(x,z,who='player'){if(salaFechada&&",
               "function freeNoObs(x,z,who='player'){if(who==='player'&&hcBarreiraLimpeza(x,z))return false;if(salaFechada&&", 'barreira limpeza')
    # 5.6 aviso ao clicar lá dentro (a rota até um ponto fechado falha aqui)
    h = _troca(h, "function routeBase0(start,end,who='player'){\n if(!free(end.x,end.z,who))return null;",
               "function routeBase0(start,end,who='player'){\n if(!free(end.x,end.z,who)){if(who==='player')try{hcAvisoTrancado(end);}catch{}return null;}", 'aviso depósito')
    # 3.1 escala do corpo da player
    h = _troca(h, "playerLastPos={...pos};const pose=body.update({clip,time,clock:npcTime,anchor});",
               "playerLastPos={...pos};const pose=body.update({clip,time,clock:npcTime,anchor,appearance:hcPlayerAparencia(selectedPlayerKey)});", 'escala player')
    # 4.4 música sem engasgo
    h = _troca(h, "SOM.carregando.set(nome,c.decodeAudioData(u.buffer).then(a=>SOM.buf.set(nome,a))",
               "SOM.carregando.set(nome,c.decodeAudioData(u.buffer).then(a=>SOM.buf.set(nome,HC_SEM_EMENDA.has(nome)?hcSemEmenda(c,a):a))", 'loop sem emenda')
    # 3.5 / 3.6 banheiro
    h = _troca(h, "const quem={nome,sexo:n.appearance?.sex==='female'?'female':'male'};",
               "const quem={nome,sexo:({'Helena':'female','Patrícia':'female','Renata':'female','Tereza':'female','Recepcionista':'female','Diarista':'female','Secretária':'female','Apoio 2':'female',"
               "'Marcos':'male','Sérgio':'male','Arnaldo':'male','Eduardo':'male','Roberto':'male','Diego':'male','Apoio 1':'male'})[nome]||(n.appearance?.sex==='female'?'female':'male')};", 'sexo do NPC')
    h = _troca(h, "quer=forca!==undefined?+forca:((tipo==='cafe'||Math.random()<.8)?andar:1-andar);",
               "quer=forca!==undefined?+forca:((tipo==='cafe'||tipo==='banheiro'||Math.random()<.8)?andar:1-andar);", 'banheiro no próprio andar')
    # 3.7 ponto em pé sem atravessar parede
    h = _troca(h, "serve=q=>free(q.x,q.z,'office')&&route(q,escada,'office');",
               "serve=q=>free(q.x,q.z,'office')&&!hcCruzaParede(p,q)&&route(q,escada,'office');", 'em pé: parede')
    h = _troca(h, "if(!achou)achou=fixos.find(q=>free(q.x,q.z,'office'))||",
               "if(!achou)achou=fixos.find(q=>free(q.x,q.z,'office')&&!hcCruzaParede(p,q))||", 'em pé: parede (reserva)')
    # 3.8 desvio de pessoas e lugar ocupado
    a = "if(dist<WALK.folga&&(ox*fx+oz*fz)/(dist||1)>.3)fator=Math.min(fator,Math.max(0,(dist-.35)/(WALK.folga-.35)));}"
    h = _troca(h, a, "hcDesvioMarca(w,ox,oz,dist,fx,fz);" + a + "if(w.desvio&&w.clock<w.desvio.ate)fator=Math.max(fator,.55);", 'desvio: marca')
    h = _troca(h, "if(move>0){const next={x:w.anchor.x+dx/d*move,z:w.anchor.z+dz/d*move};",
               "if(move>0){let next={x:w.anchor.x+dx/d*move,z:w.anchor.z+dz/d*move};const hcDv=hcDesvioPasso(w,dx/d,dz/d,move);if(hcDv)next=hcDv;", 'desvio: passo')
    h = _troca(h, "o.lugar.seat.z===l.seat.z));if(!op.length)return null;",
               "o.lugar.seat.z===l.seat.z));if(!VIDA_TIPOS[d.tipo]?.oculto&&d.tipo!=='reuniao')op=op.filter(l=>![...VIDA.ativos.values()].some(o=>o.lugar&&o.lugar.andar===l.andar&&Math.hypot(o.lugar.x-l.x,o.lugar.z-l.z)<.6));if(!op.length)return null;", 'lugar ocupado')
    # 3.3 Caio sentado
    h = _troca(h, "'Apoio 1':[.06,.10]", "'Apoio 1':[.11,.13]", 'Caio sentado')
    # 3.4 celular na mão
    h = _troca(h, "desenharObjeto('vida-'+nome,cel?VIDA.celular:item.base,{x:m.x,y:m.y-(cel?.07:.05),z:m.z},[0,1,0],F);",
               "desenharObjeto('vida-'+nome,cel?VIDA.celular:item.base,cel?hcCelularPos(m,vp.head,VIDA.celular):{x:m.x,y:m.y-.05,z:m.z},[0,1,0],F);", 'celular na mão')
    # 4.1 memória: cloneBase das peças do catálogo aponta para a malha do catálogo (ninguém escreve nela; só lê)
    h = _troca(h, "const [w,h,d]=item.size,mesh=item.base.slice();", "const [w,h,d]=item.size,mesh=item.base;   /* [1.4.0] 4.1 sem cópia: cloneBase só é lido */", 'memória cloneBase')
    # tela de save
    h = _save(h)
    # 1.6 escurecer
    k = h.rfind('</body>')
    h = h[:k] + JS_ESCURECER + h[k:]
    return h
