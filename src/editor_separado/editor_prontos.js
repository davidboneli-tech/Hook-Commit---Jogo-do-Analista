/* ⭐ Objetos prontos (pacote de 28/11/2026, pedido do David: "editei a impressora com o som e as luzinhas de LED;
   quero baixar esse arquivo e abrir no editor depois, para a impressora já vir pré-salva").
   Um objeto pronto guarda: qual objeto do catálogo, medidas, giro, inclinação, espelho e altura, o som (com os ajustes
   do estúdio e, se for som seu, o próprio áudio), as luzes e o movimento.
   - ⭐ Guardar nos meus objetos prontos → aparece no catálogo, em "⭐ Meus objetos prontos" (fica no banco da página).
   - ⬇ Baixar arquivo .hcobjeto → um arquivo seu, para guardar no computador ou levar para outro editor.
   - ⬆ Abrir arquivo .hcobjeto → entra em "⭐ Meus objetos prontos".
   Para usar: arraste do catálogo para o escritório, como qualquer objeto; ele já chega com som e luz. */
(()=>{
 const $=(s,r=document)=>r.querySelector(s);
 const root=()=>document.getElementById('hc-integrated');
 const ed=()=>root()?.hcEdit;
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const aviso=t=>{const a=$('#hce-aviso');if(!a)return;a.textContent=t;a.classList.add('vis');clearTimeout(aviso.t);aviso.t=setTimeout(()=>a.classList.remove('vis'),4200);};
 const X=()=>{const e=window.hceExtras?.()||{pecas:{}};e.prontos=e.prontos||[];return e;};
 const CAT='⭐ Meus objetos prontos';
 const sel=()=>{const p=ed()?.state?.sel;return p&&!p.deleted?p:null;};
 const chave=p=>(ed().cF()?.name||'')+'|'+p.id;
 const snake=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^\w]+/g,'_').replace(/^_|_$/g,'').toLowerCase()||'objeto';
 const r3=v=>Math.round((+v||0)*1000)/1000;

 /* ---------- montar o pacote do objeto escolhido ---------- */
 async function empacotar(p,nome,comAudio){const e=X().pecas[chave(p)]||{},item=(ed().catalog||[]).find(it=>it.id===p.catalogId);
  const o={formato:'hook-commit-objeto',versao:1,nome:nome||p.name,catalogId:p.catalogId||null,catalogNome:item?.name||p.name,criado:new Date().toISOString(),
   medidas:{sx:r3(p.sx||1),sy:r3(p.sy||1),sz:r3(p.sz||1),giro:Math.round((p.rot||0)*90),tiltX:r3(p.tiltX),tiltZ:r3(p.tiltZ),mirrorX:!!p.mirrorX,mirrorZ:!!p.mirrorZ,dy:r3(p.dy)},
   som:null,luzes:(e.luzes||[]).map(L=>{const c=JSON.parse(JSON.stringify(L));delete c.fase;return c;}),mov:e.mov?{...e.mov}:null};
  const ref=window.hceSom?.normal(e.som);if(ref){o.som={...e.som,ref:undefined,nome:undefined,url:undefined,pacote:await window.hceSom.exportar(ref,comAudio)};}
  return o;}

 /* ---------- botões no painel do objeto ---------- */
 function card(novoCard){novoCard('hce-c-pronto','⭐ Objeto pronto (salvar com som e luz)',`<div class="hce-cc-1" id="hce-pronto">
   <label>Nome<input type="text" id="hce-pronto-nome" placeholder="ex.: impressora_com_led"></label>
   <button type="button" class="hce-up" data-p="guardar">⭐ Guardar nos meus objetos prontos</button>
   <div class="hce-linha2"><button type="button" class="hce-bt cinza" data-p="baixar">⬇ Baixar .hcobjeto</button><button type="button" class="hce-bt cinza" data-p="abrir">⬆ Abrir .hcobjeto</button></div>
   <input type="file" id="hce-pronto-arq" accept=".hcobjeto,.json,application/json" multiple hidden>
   <p class="hce-sub" style="margin:0">Guarda o objeto com medidas, giro, som, luzes e movimento. Depois é só arrastar de "${CAT}", no catálogo.</p></div>`);
  const box=$('#hce-pronto');
  box.querySelector('#hce-pronto-nome').addEventListener('keydown',e=>e.stopPropagation());
  box.addEventListener('click',async e=>{const b=e.target.closest('[data-p]');if(!b)return;const k=b.dataset.p;
   if(k==='abrir'){$('#hce-pronto-arq').click();return;}
   const p=sel();if(!p){aviso('Escolha um objeto no escritório primeiro');return;}
   if(!p.catalogId){aviso('⚠️ Este objeto é fixo do cenário (não vem do catálogo). Escolha um objeto do catálogo para guardar como pronto.');return;}
   const nome=snake($('#hce-pronto-nome').value||p.name);
   if(k==='guardar'){b.disabled=true;try{const o=await empacotar(p,nome,false);const L=X().prontos,i=L.findIndex(x=>x.nome===nome);o.id=i>=0?L[i].id:Date.now().toString(36);if(i>=0)L[i]=o;else L.push(o);
     await window.hceSalvarExtras?.();window.hceRecatalogo?.(CAT);aviso('⭐ "'+nome+'" guardado. Está no catálogo, em '+CAT+'.');}finally{b.disabled=false;}}
   if(k==='baixar'){b.disabled=true;try{const dl=window.claude?.use?await claude.use('downloads'):null;if(!dl){aviso('⚠️ Baixar só funciona pelo link do claude.ai');return;}
     const o=await empacotar(p,nome,true);await dl.save({filename:nome+'.hcobjeto',data:new Blob([JSON.stringify(o,null,1)],{type:'application/json'})});aviso('⬇ '+nome+'.hcobjeto pronto para salvar');}
    catch(er){aviso('⚠️ Não deu para baixar ('+(er?.code||er?.message||'erro')+')');}finally{b.disabled=false;}}});
  $('#hce-pronto-arq').onchange=async e=>{const fs=[...e.target.files];e.target.value='';let ok=0;
   for(const f of fs){try{const o=JSON.parse(await f.text());if(o.formato!=='hook-commit-objeto')throw new Error('não é um objeto pronto');
     if(!(ed().catalog||[]).some(it=>it.id===o.catalogId)){aviso('⚠️ "'+(o.nome||f.name)+'" usa um objeto que não está no catálogo deste editor');continue;}
     /* o áudio do arquivo vira um som seu (no banco); o pronto guarda só a referência */
     if(o.som?.pacote){const ref=await window.hceSom?.importar(o.som.pacote,o.nome);if(ref)o.som.pacote={base:ref,aj:{},nome:o.som.pacote.nome};else o.som=null;}
     o.id=Date.now().toString(36)+ok;const L=X().prontos,i=L.findIndex(x=>x.nome===o.nome);if(i>=0)L[i]=o;else L.push(o);ok++;}
    catch(er){aviso('⚠️ '+f.name+': '+(er?.message||'não abriu'));}}
   if(ok){await window.hceSalvarExtras?.();window.hceRecatalogo?.(CAT);aviso('⬆ '+ok+' objeto(s) pronto(s) em '+CAT+'. Arraste para o escritório.');}};
  setInterval(()=>{const p=sel(),i=$('#hce-pronto-nome');if(i&&document.activeElement!==i&&p&&i.dataset.para!==String(p.id)){i.dataset.para=p.id;i.value=X().pecas[chave(p)]?.pronto||'';i.placeholder=p.name||'nome';}},400);}

 /* ---------- catálogo: lista e arrastar ---------- */
 function lista(){return X().prontos;}
 function itemDe(o){return (ed()?.catalog||[]).find(it=>it.id===o.catalogId);}
 let pendente=null;   // {o, ids (peças que já existiam), ate}
 function arrastar(o,b,e){const it=itemDe(o),E=ed();if(!it||!E){aviso('⚠️ Objeto do catálogo não encontrado');return;}
  pendente={o,ids:new Set((E.cF()?.pieces||[]).map(q=>q.id)),andar:E.cF()?.name,ate:performance.now()+120000};try{E.beginCatalogDrag(it,b,e);}catch{}}
 /* quando o objeto novo aparece no escritório, recebe tudo o que estava guardado */
 setInterval(async()=>{if(!pendente)return;const E=ed(),F=E?.cF();if(!F||performance.now()>pendente.ate){pendente=null;return;}
  if(E.dragState?.active||E.dragState?.item)return;
  const p=F.pieces.find(q=>!q.deleted&&!pendente.ids.has(q.id)&&q.catalogId===pendente.o.catalogId);if(!p)return;const o=pendente.o;pendente=null;
  try{const M=o.medidas||{};Object.assign(p,{sx:M.sx||1,sy:M.sy||1,sz:M.sz||1,tiltX:M.tiltX||0,tiltZ:M.tiltZ||0,mirrorX:!!M.mirrorX,mirrorZ:!!M.mirrorZ});if(M.dy)p.dy=M.dy;
   E.applyPiece(F,p);if(M.giro)E.setRotationDegrees?.(M.giro);E.changed?.(p);}catch(er){console.warn('pronto',er);}
  const k=chave(p),e=X().pecas[k]=X().pecas[k]||{};e.pronto=o.nome;
  if(o.luzes?.length)e.luzes=o.luzes.map(L=>({...JSON.parse(JSON.stringify(L)),id:Date.now().toString(36)+Math.random().toString(36).slice(2,6)}));
  if(o.mov)e.mov={...o.mov};
  if(o.som?.pacote){const ref=await window.hceSom?.importar(o.som.pacote,o.nome);if(ref){const s={...o.som,ref};delete s.pacote;e.som=s;}}
  aviso('⭐ '+o.nome+' chegou com '+[o.som?'som':null,o.luzes?.length?o.luzes.length+' luz(es)':null,o.mov?.tipo?'movimento':null].filter(Boolean).join(', ')||'⭐ '+o.nome);},250);
 function apagar(o){const L=X().prontos,i=L.indexOf(o);if(i>=0)L.splice(i,1);window.hceSalvarExtras?.();window.hceRecatalogo?.(CAT);aviso('🗑 "'+o.nome+'" saiu dos objetos prontos');}
 window.hceProntos={CAT,card,lista,itemDe,arrastar,apagar};
})();
