/* 🎚️ Estúdio de som do editor (pacote de 28/11/2026, pedido do David: "liberdade de edição de áudio", "editar os sons pré-programados").
   - Toca os sons no editor com um tocador próprio (o do jogo só toca depois que o jogador entra).
   - Todo som (do jogo, enviado pelo David ou versão editada) tem ajustes: volume, tom, corte (início e fim), entrada e saída suaves,
     abafar, graves, agudos, eco, repetir e tocar ao contrário. Mudar um som do jogo muda em todos os objetos que o usam;
     "＋ Salvar como versão nova" cria uma variação separada.
   - "Usar meu som": o mp3/wav vira um wav leve (mono, 22 kHz, até 30 s) guardado no banco da página, em partes.
   Referência de som: 'p:nome' (do jogo) · 'm:id' (meu som) · 'e:id' (versão editada) · 'u:url' (envio antigo). */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),4200);};
 const X=()=>{const e=window.hceExtras?.()||{};e.sons=e.sons||[];e.somAj=e.somAj||{};e.somVar=e.somVar||[];return e;};
 const NOMES={impressora:'🖨️ Impressora imprimindo',xerox:'🖨️ Xerox',fax:'📠 Fax',modem:'📞 Modem',clique1:'🔘 Clique',clique2:'🥫 Máquina (clique da lata)',bebedouro:'💧 Bebedouro / água',torneira:'🚰 Torneira',cafeteira:'☕ Cafeteira',gole:'☕ Gole',porta:'🚪 Porta / gaveta',cadeira:'🪑 Cadeira',celular:'📱 Celular',hookzap:'💬 HookZap (mensagem)',passos:'👣 Passos',teclado1:'⌨️ Teclado 1',teclado2:'⌨️ Teclado 2',teclado3:'⌨️ Teclado 3',servidor:'🖥️ Servidor',ambiente:'🏢 Ambiente do escritório'};
 const PADRAO={vol:1,tom:1,ini:0,fim:null,fadeIn:0,fadeOut:0,abafado:20000,grave:0,agudo:0,eco:0,ecoT:.25,rep:1,rev:false};
 let ctx=null,atual=null;const bufs=new Map(),revs=new WeakMap();

 function contexto(){if(!ctx){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ctx=new C();}if(ctx.state==='suspended')ctx.resume().catch(()=>{});return ctx;}
 const deB64=s=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u.buffer;};
 const paraB64=u=>{let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s);};
 async function banco(){try{return window.claude?.use?await claude.use('db'):null;}catch{return null;}}

 /* ---------- lista e ajustes ---------- */
 function normal(s){if(!s)return '';if(s.ref)return s.ref;if(s.url)return 'u:'+s.url;if(s.nome)return 'p:'+s.nome;return '';}
 function lista(){const e=X(),L=[],ch=window.__hceSomChaves||{};
  const jogo=Object.keys(ch).sort((a,b)=>(NOMES[a]||a).localeCompare(NOMES[b]||b,'pt'));
  for(const n of jogo)L.push({ref:'p:'+n,nome:(NOMES[n]||n)+(e.somAj['p:'+n]?' ✎':''),grupo:'🎮 Sons do jogo'});
  for(const s of e.sons)L.push({ref:s.db?'m:'+s.id:'u:'+s.url,nome:'🎵 '+s.nome,grupo:'🎵 Meus sons'});
  for(const v of e.somVar)L.push({ref:'e:'+v.id,nome:'🎚️ '+v.nome,grupo:'🎚️ Versões editadas'});return L;}
 function nomeDe(ref){return lista().find(x=>x.ref===ref)?.nome?.replace(' ✎','')||ref;}
 function opcoes(sel){const g={};for(const x of lista())(g[x.grupo]=g[x.grupo]||[]).push(x);
  return Object.entries(g).map(([t,xs])=>`<optgroup label="${esc(t)}">${xs.map(x=>`<option value="${esc(x.ref)}" ${x.ref===sel?'selected':''}>${esc(x.nome)}</option>`).join('')}</optgroup>`).join('');}
 const variante=ref=>X().somVar.find(v=>'e:'+v.id===ref);
 function ajDe(ref){const v=variante(ref);return {...PADRAO,...(v?v.aj:X().somAj[ref]||{})};}
 function gravarAj(ref,a){const lim={};for(const k in a)if(a[k]!==PADRAO[k])lim[k]=a[k];const v=variante(ref);if(v)v.aj=lim;else if(Object.keys(lim).length)X().somAj[ref]=lim;else delete X().somAj[ref];}

 /* ---------- carregar o áudio ---------- */
 async function buffer(ref){if(bufs.has(ref))return bufs.get(ref);const c=contexto();if(!c)throw new Error('sem áudio');let dados;
  if(ref.startsWith('e:')){const v=variante(ref);if(!v)throw new Error('versão sumiu');return buffer(v.base);}
  if(ref.startsWith('p:')){const k=(window.__hceSomChaves||{})[ref.slice(2)];if(!k)throw new Error('som não achado');dados=deB64(globalThis.hcDado(k));}
  else if(ref.startsWith('m:')){const s=X().sons.find(q=>q.db&&q.id===ref.slice(2));if(!s)throw new Error('som não achado');const db=await banco();if(!db)throw new Error('banco fora do ar');
   let b='';for(let k=0;k<s.partes;k++){const d=await db.doc('sonsdados/'+s.id+'-'+k).get();if(!d.exists)throw new Error('parte '+k+' faltando');b+=d.data().b64;}dados=deB64(b);}
  else if(ref.startsWith('u:'))dados=await (await fetch(ref.slice(2))).arrayBuffer();
  else throw new Error('sem som');
  const a=await c.decodeAudioData(dados);bufs.set(ref,a);return a;}
 function reverso(c,b){if(revs.has(b))return revs.get(b);const r=c.createBuffer(b.numberOfChannels,b.length,b.sampleRate);for(let ch=0;ch<b.numberOfChannels;ch++){const s=b.getChannelData(ch),d=r.getChannelData(ch);for(let i=0,n=s.length;i<n;i++)d[i]=s[n-1-i];}revs.set(b,r);return r;}

 /* ---------- a corrente de efeitos (a mesma para ouvir e para gerar o .wav) ---------- */
 function montar(c,buf,a,dest,t0,volX=1){
  if(a.rev)buf=reverso(c,buf);
  const ini=Math.max(0,Math.min(+a.ini||0,buf.duration-.02)),fim=Math.min(buf.duration,a.fim==null?buf.duration:Math.max(ini+.02,+a.fim)),trecho=fim-ini,tom=+a.tom||1,uma=trecho/tom,rep=Math.max(1,Math.round(+a.rep||1));
  const g=c.createGain();g.gain.value=(a.vol??1)*volX;
  const lp=c.createBiquadFilter();lp.type='lowpass';lp.frequency.value=Math.max(200,+a.abafado||20000);
  const gr=c.createBiquadFilter();gr.type='lowshelf';gr.frequency.value=250;gr.gain.value=+a.grave||0;
  const ag=c.createBiquadFilter();ag.type='highshelf';ag.frequency.value=3500;ag.gain.value=+a.agudo||0;
  lp.connect(gr);gr.connect(ag);ag.connect(g);g.connect(dest);
  if(a.eco>0){const d=c.createDelay(2);d.delayTime.value=Math.max(.05,Math.min(1.5,+a.ecoT||.25));const fb=c.createGain();fb.gain.value=.4;const w=c.createGain();w.gain.value=+a.eco;ag.connect(d);d.connect(fb);fb.connect(d);d.connect(w);w.connect(g);}
  const fontes=[];
  for(let k=0;k<rep;k++){const s=c.createBufferSource();s.buffer=buf;s.playbackRate.value=tom;const env=c.createGain(),t=t0+k*uma,fi=Math.min(+a.fadeIn||0,uma/2),fo=Math.min(+a.fadeOut||0,uma/2);
   env.gain.setValueAtTime(fi>0?0:1,t);if(fi>0)env.gain.linearRampToValueAtTime(1,t+fi);
   if(fo>0){env.gain.setValueAtTime(1,t+uma-fo);env.gain.linearRampToValueAtTime(0,t+uma);}
   s.connect(env);env.connect(lp);s.start(t,ini,trecho);fontes.push(s);}
  return {fontes,total:rep*uma,cauda:a.eco>0?Math.min(4,(+a.ecoT||.25)*8):0,ini,fim,tom,uma,t0,saida:g};}
 function parar(){if(atual){for(const s of atual.fontes)try{s.stop();}catch{}try{atual.saida.disconnect();}catch{}atual=null;}}
 async function tocar(ref,o={}){parar();const c=contexto();if(!c){aviso('⚠️ Este navegador não toca áudio');return null;}
  try{const buf=await buffer(ref);const a={...ajDe(ref),...(o.aj||{})};atual=montar(c,buf,a,c.destination,c.currentTime+.03,o.vol??1);atual.buf=buf;return atual;}
  catch(e){aviso('⚠️ Não consegui tocar ('+(e?.message||'erro')+')');return null;}}

 /* ---------- gerar .wav com os ajustes ---------- */
 function wav(b,canais){const n=b.length,sr=b.sampleRate,ch=canais||b.numberOfChannels,out=new DataView(new ArrayBuffer(44+n*ch*2));const w=(o,s)=>{for(let i=0;i<s.length;i++)out.setUint8(o+i,s.charCodeAt(i));};
  w(0,'RIFF');out.setUint32(4,36+n*ch*2,true);w(8,'WAVE');w(12,'fmt ');out.setUint32(16,16,true);out.setUint16(20,1,true);out.setUint16(22,ch,true);out.setUint32(24,sr,true);out.setUint32(28,sr*ch*2,true);out.setUint16(32,ch*2,true);out.setUint16(34,16,true);w(36,'data');out.setUint32(40,n*ch*2,true);
  const d=[];for(let c=0;c<ch;c++)d.push(b.getChannelData(Math.min(c,b.numberOfChannels-1)));let o=44;for(let i=0;i<n;i++)for(let c=0;c<ch;c++){const v=Math.max(-1,Math.min(1,d[c][i]));out.setInt16(o,v<0?v*32768:v*32767,true);o+=2;}return new Uint8Array(out.buffer);}
 async function renderizar(ref){const buf=await buffer(ref),a=ajDe(ref),sr=buf.sampleRate;const ini=Math.max(0,Math.min(+a.ini||0,buf.duration-.02)),fim=Math.min(buf.duration,a.fim==null?buf.duration:Math.max(ini+.02,+a.fim));
  const total=(fim-ini)/(+a.tom||1)*Math.max(1,Math.round(+a.rep||1)),cauda=a.eco>0?Math.min(4,(+a.ecoT||.25)*8):0;
  const len=Math.ceil((total+cauda)*sr)+1,oc=new OfflineAudioContext(Math.min(2,buf.numberOfChannels),len,sr);montar(oc,buf,a,oc.destination,0);return wav(await oc.startRendering());}

 /* ---------- "Usar meu som": vira wav leve e vai para o banco ---------- */
 async function enviar(f){if(!f)return null;const c=contexto();if(!c){aviso('⚠️ Este navegador não abre áudio');return null;}
  const db=await banco();if(!db){aviso('⚠️ Para guardar sons, abra o editor pelo link do claude.ai');return null;}
  try{aviso('⏳ Abrindo '+f.name+'…');const orig=await c.decodeAudioData(await f.arrayBuffer());const dur=Math.min(30,orig.duration);
   const SR=22050,oc=new OfflineAudioContext(1,Math.ceil(dur*SR),SR),s=oc.createBufferSource();s.buffer=orig;s.connect(oc.destination);s.start(0,0,dur);
   const leve=await oc.startRendering(),b64=paraB64(wav(leve,1)),id=Date.now().toString(36)+Math.random().toString(36).slice(2,6),TAM=240000,partes=Math.ceil(b64.length/TAM);
   aviso('⬆️ Guardando '+f.name+' ('+partes+' parte'+(partes>1?'s':'')+')…');
   for(let k=0;k<partes;k++)await db.doc('sonsdados/'+id+'-'+k).set({b64:b64.slice(k*TAM,(k+1)*TAM)});
   const nome=f.name.replace(/\.[^.]+$/,'').slice(0,40);X().sons.push({id,nome,dur:+dur.toFixed(2),partes,db:1});bufs.set('m:'+id,leve);
   await window.hceSalvarExtras?.();
   aviso('🎵 Som guardado: '+nome+(orig.duration>30?' (cortei em 30 s)':''));return 'm:'+id;}
  catch(e){aviso('⚠️ Não consegui usar esse arquivo ('+(e?.code||e?.message||'erro')+'). Tente mp3 ou wav.');return null;}}

 /* ---------- 🎚️ janela do estúdio ---------- */
 const CTL=[['vol','🔊 Volume','%',0,2,.05,100],['tom','🎵 Tom e velocidade','×',.5,2,.05,1],['fadeIn','↗️ Entrada suave','s',0,3,.05,1],['fadeOut','↘️ Saída suave','s',0,3,.05,1],
  ['abafado','🧱 Abafar (atrás da parede)','Hz',300,20000,100,1],['grave','🔈 Graves','dB',-15,15,1,1],['agudo','🔔 Agudos','dB',-15,15,1,1],['eco','🏛️ Eco','%',0,.9,.05,100],['ecoT','⏱️ Tempo do eco','s',.05,1.5,.05,1],['rep','🔁 Repetir','vezes',1,8,1,1]];
 let J=null;
 function abrir(ref,aoUsar){fechar();const L=lista();if(!ref||!L.some(x=>x.ref===ref))ref=L[0]?.ref;if(!ref){aviso('Nenhum som disponível');return;}
  J={ref,aoUsar,a:ajDe(ref),buf:null,arr:null};
  const f=document.createElement('div');f.className='hce hce-est-fundo';f.id='hce-est';
  f.innerHTML=`<div class="hce-est"><div class="hce-est-cab"><b>🎚️ Estúdio de som</b><select id="hce-est-ref">${opcoes(ref)}</select><button type="button" class="hce-est-x" data-e="x" title="Fechar">✕</button></div>
   <div class="hce-est-onda"><canvas id="hce-est-cv"></canvas><div class="hce-est-dica">Arraste as barras amarelas para cortar o começo e o fim</div></div>
   <div class="hce-est-tempo" id="hce-est-tempo"></div>
   <div class="hce-est-ctl">${CTL.map(([k,t,u,mn,mx,st,mult])=>`<label class="hce-est-c"><span>${t}</span><div><input type="range" data-k="${k}" min="${mn}" max="${mx}" step="${st}"><input type="number" data-n="${k}" min="${+(mn*mult).toFixed(2)}" max="${+(mx*mult).toFixed(2)}" step="${+(st*mult).toFixed(2)}"><i>${u}</i></div></label>`).join('')}
    <label class="hce-est-c hce-est-chk"><span>⏪ Tocar ao contrário</span><div><input type="checkbox" data-k="rev"></div></label></div>
   <p class="hce-est-nota" id="hce-est-nota"></p>
   <div class="hce-est-pe"><button type="button" class="hce-bt verde" data-e="ouvir">▶ Ouvir</button><button type="button" class="hce-bt cinza" data-e="parar">⏹ Parar</button><button type="button" class="hce-bt cinza" data-e="orig">↺ Voltar ao original</button>
    <span style="flex:1"></span><button type="button" class="hce-bt cinza" data-e="nova">＋ Salvar como versão nova</button><button type="button" class="hce-bt cinza" data-e="baixar">⬇ Baixar .wav</button>${aoUsar?'<button type="button" class="hce-bt ouro" data-e="usar">✓ Usar neste objeto</button>':'<button type="button" class="hce-bt ouro" data-e="x">✓ Pronto</button>'}</div></div>`;
  document.body.append(f);
  f.addEventListener('pointerdown',e=>{if(e.target===f)fechar();});
  f.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Escape')fechar();});
  $('#hce-est-ref').onchange=e=>trocarRef(e.target.value);
  f.querySelectorAll('[data-k]').forEach(i=>i.addEventListener('input',()=>mudar(i.dataset.k,i.type==='checkbox'?i.checked:+i.value)));
  f.querySelectorAll('[data-n]').forEach(i=>i.addEventListener('change',()=>{const c=CTL.find(q=>q[0]===i.dataset.n);let v=+i.value/c[6];if(!isFinite(v))return;v=Math.max(c[3],Math.min(c[4],v));mudar(c[0],v);}));
  f.querySelector('.hce-est').addEventListener('click',async e=>{const b=e.target.closest('[data-e]');if(!b)return;const k=b.dataset.e;
   if(k==='x')fechar();else if(k==='ouvir')ouvir();else if(k==='parar'){parar();}
   else if(k==='orig'){J.a={...PADRAO};gravarAj(J.ref,J.a);encher();if(J.buf)desenhar();ouvir();}
   else if(k==='nova'){const base=J.ref.startsWith('e:')?variante(J.ref).base:J.ref,id=Date.now().toString(36),n=(nomeDe(base).replace(/^\S+\s/,'')+' editado').slice(0,40);
    X().somVar.push({id,nome:n,base,aj:{}});gravarAj('e:'+id,J.a);if(!J.ref.startsWith('e:')){X().somAj[J.ref]&&delete X().somAj[J.ref];}
    $('#hce-est-ref').innerHTML=opcoes('e:'+id);J.ref='e:'+id;nota();aviso('🎚️ Versão nova: '+n+'. O som original voltou ao normal.');window.hceSalvarExtras?.();}
   else if(k==='baixar'){try{const dl=window.claude?.use?await claude.use('downloads'):null;if(!dl){aviso('⚠️ Baixar só funciona pelo link do claude.ai');return;}
    const d=await renderizar(J.ref);await dl.save({filename:nomeDe(J.ref).replace(/^\S+\s/,'').normalize('NFD').replace(/[^\w]+/g,'_').toLowerCase()+'.wav',data:new Blob([d],{type:'audio/wav'})});}catch(er){aviso('⚠️ Não deu para baixar ('+(er?.code||er?.message||'erro')+')');}}
   else if(k==='usar'){const r=J.ref,cb=J.aoUsar;fechar();cb?.(r);window.hceSalvarExtras?.();}});
  arrastarCorte();trocarRef(ref);}
 function fechar(){parar();$('#hce-est')?.remove();J=null;}
 async function trocarRef(ref){J.ref=ref;J.a=ajDe(ref);J.buf=null;encher();nota();desenhar();
  try{J.buf=await buffer(ref);if(J?.ref!==ref)return;J.picos=null;encher();desenhar();}catch(e){aviso('⚠️ Não consegui abrir esse som ('+(e?.message||'erro')+')');}}
 function nota(){const r=J.ref,n=$('#hce-est-nota');if(!n)return;n.textContent=r.startsWith('e:')?'Versão editada: muda só onde ela é usada.':r.startsWith('p:')?'Som do jogo: o ajuste vale para todos os objetos e rotinas que usam este som. Para mudar só um, use "＋ Salvar como versão nova".':'Seu som: o ajuste vale para todos os objetos que o usam.';}
 function encher(){const f=$('#hce-est');if(!f)return;
  for(const [k,,,,,,m] of CTL){const r=f.querySelector(`[data-k="${k}"]`),n=f.querySelector(`[data-n="${k}"]`);r.value=J.a[k];if(document.activeElement!==n)n.value=+(J.a[k]*m).toFixed(2);}
  f.querySelector('[data-k="rev"]').checked=!!J.a.rev;
  const d=J.buf?.duration||0,ini=J.a.ini||0,fim=J.a.fim??d,t=$('#hce-est-tempo');
  if(t)t.innerHTML=d?`Corte: <b>${ini.toFixed(2)} s</b> até <b>${fim.toFixed(2)} s</b> · tocando <b>${((fim-ini)/(J.a.tom||1)*Math.max(1,J.a.rep||1)).toFixed(2)} s</b> de ${d.toFixed(2)} s`:'Carregando…';}
 function mudar(k,v){J.a[k]=v;gravarAj(J.ref,J.a);encher();if(k==='rev'||k==='ini'||k==='fim')desenhar();clearTimeout(mudar.t);mudar.t=setTimeout(ouvir,k==='rep'?0:350);}
 async function ouvir(){if(!J)return;const r=await tocar(J.ref);if(!r||!J)return;J.toc=r;anim();}
 function anim(){if(!J||!atual||atual!==J.toc)return desenhar();desenhar();requestAnimationFrame(anim);}

 /* onda: picos por coluna + corte + cursor */
 function desenhar(){const cv=$('#hce-est-cv');if(!cv)return;const W=cv.clientWidth*devicePixelRatio,H=cv.clientHeight*devicePixelRatio;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;J.picos=null;}
  const g=cv.getContext('2d');g.clearRect(0,0,W,H);const b=J?.buf;if(!b){g.fillStyle='#b9ad95';g.font=`${14*devicePixelRatio}px sans-serif`;g.fillText('Carregando o som…',16*devicePixelRatio,H/2);return;}
  if(!J.picos||J.picos.rev!==!!J.a.rev){const d=b.getChannelData(0),n=Math.max(1,Math.floor(W)),p=new Float32Array(n),passo=d.length/n;for(let x=0;x<n;x++){let m=0;const a=Math.floor(x*passo),z=Math.min(d.length,Math.floor((x+1)*passo));for(let i=a;i<z;i+=4){const v=Math.abs(d[i]);if(v>m)m=v;}p[x]=m;}if(J.a.rev)p.reverse();J.picos=p;J.picos.rev=!!J.a.rev;}
  const dur=b.duration,x0=(J.a.ini||0)/dur*W,x1=(J.a.fim??dur)/dur*W,mid=H/2,max=Math.max(.05,...J.picos);
  for(let x=0;x<J.picos.length;x++){const h=J.picos[x]/max*(mid-6);g.fillStyle=x>=x0&&x<=x1?'#2f8f6b':'#cfc6b4';g.fillRect(x,mid-h,1,h*2||1);}
  g.fillStyle='rgba(40,30,10,.08)';g.fillRect(0,0,x0,H);g.fillRect(x1,0,W-x1,H);
  for(const x of [x0,x1]){g.fillStyle='#f2b632';g.fillRect(x-2*devicePixelRatio,0,4*devicePixelRatio,H);g.beginPath();g.arc(x,10*devicePixelRatio,7*devicePixelRatio,0,7);g.fill();}
  if(atual&&atual===J.toc){const el=ctx.currentTime-atual.t0;if(el>=0&&el<=atual.total){const pos=atual.ini+(el%atual.uma)*atual.tom,x=pos/dur*W;g.fillStyle='#e0533d';g.fillRect(x-1,0,2*devicePixelRatio,H);}}}
 function arrastarCorte(){const cv=$('#hce-est-cv');let qual=null;
  const t=e=>{const r=cv.getBoundingClientRect();return Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))*(J.buf?.duration||0);};
  cv.addEventListener('pointerdown',e=>{if(!J.buf)return;const v=t(e),d=J.buf.duration,i=J.a.ini||0,f=J.a.fim??d;qual=Math.abs(v-i)<Math.abs(v-f)?'ini':'fim';cv.setPointerCapture(e.pointerId);mover(v);});
  cv.addEventListener('pointermove',e=>{if(qual)mover(t(e));});
  cv.addEventListener('pointerup',()=>{if(!qual)return;qual=null;gravarAj(J.ref,J.a);ouvir();});
  function mover(v){const d=J.buf.duration;if(qual==='ini')J.a.ini=+Math.min(v,(J.a.fim??d)-.05).toFixed(3);else{const f=+Math.max(v,(J.a.ini||0)+.05).toFixed(3);J.a.fim=f>=d-.005?null:f;}encher();desenhar();}}
 window.addEventListener('resize',()=>{if(J){J.picos=null;desenhar();}});

 /* ---------- objeto pronto: o som vai junto no arquivo ---------- */
 async function guardarB64(b64,nome,dur){const db=await banco();if(!db)throw new Error('banco fora do ar');const id=Date.now().toString(36)+Math.random().toString(36).slice(2,6),TAM=240000,partes=Math.ceil(b64.length/TAM);
  for(let k=0;k<partes;k++)await db.doc('sonsdados/'+id+'-'+k).set({b64:b64.slice(k*TAM,(k+1)*TAM)});X().sons.push({id,nome:String(nome||'som').slice(0,40),dur:+(+dur||0).toFixed(2),partes,db:1});return 'm:'+id;}
 async function exportar(ref,comAudio){if(!ref)return null;const v=variante(ref),base=v?v.base:ref,o={base,aj:ajDe(ref),nome:nomeDe(ref)};
  if(comAudio&&(base.startsWith('m:')||base.startsWith('u:'))){try{const b=await buffer(base);o.audio=paraB64(wav(b,1));o.dur=b.duration;o.audioNome=nomeDe(base).replace(/^\S+\s/,'');}catch{}}return o;}
 async function importar(o,nome){if(!o?.base)return null;let base=o.base;
  if((base.startsWith('m:')&&!X().sons.some(q=>q.db&&'m:'+q.id===base))||base.startsWith('u:')){if(!o.audio){aviso('⚠️ O som deste objeto não veio no arquivo');return null;}try{base=await guardarB64(o.audio,o.audioNome||nome,o.dur);}catch(e){aviso('⚠️ Não consegui guardar o som ('+(e?.message||'erro')+')');return null;}}
  if(base.startsWith('p:')&&!(window.__hceSomChaves||{})[base.slice(2)])return null;
  const lim={};for(const k in o.aj||{})if(o.aj[k]!==PADRAO[k])lim[k]=o.aj[k];if(!Object.keys(lim).length)return base;
  const ja=X().somVar.find(v=>v.base===base&&JSON.stringify(v.aj)===JSON.stringify(lim));if(ja)return 'e:'+ja.id;
  const id=Date.now().toString(36)+Math.random().toString(36).slice(2,5);X().somVar.push({id,nome:String(o.nome||nome||'som').replace(/^\S+\s/,'').slice(0,34)+' ('+String(nome||'pronto').slice(0,20)+')',base,aj:lim});return 'e:'+id;}
 window.hceSom={lista,opcoes,normal,nomeDe,tocar,parar,abrir,enviar,ajDe,renderizar,exportar,importar};
})();
