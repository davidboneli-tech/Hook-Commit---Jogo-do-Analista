"""1.4.0 · gavetas do arquivo de aço (pedido do David, 04/12/2026).
O modelo "File Cabinet" (asset-232, Office Pack) já tem as quatro gavetas por dentro (frente, laterais, fundo).
Aqui só a de CIMA e a de BAIXO deslizam 30 cm para a frente; as do meio ficam fixas.
- Gaveta de cima: abre sozinha quando um NPC chega ao arquivo (rotina da aba Vida) e fecha quando ele termina.
- Gaveta de baixo: é dos jogadores. O jogador clica no arquivo, anda até a frente dele, vira, se abaixa
  (clipe "procurar" dos players, player_procurar_140.py) e a gaveta de baixo abre de 1,6 s a 10,8 s.
  Clicar em outro lugar no meio cancela e fecha a gaveta. Sem o clipe (pleno/sênior), fica parado na frente.
- Vale para todas as peças feitas do asset-232: arquivo_de_aco_01, _02 e _03.
- A peça do David não muda: o jogo desenha a mesma malha, só com os triângulos da gaveta deslocados.
uso como módulo, depois do editor_dados: h = gaveta_140.aplicar(h)"""

ABRE = 0.30      # metros
T_ABRE = 0.5     # segundos para abrir ou fechar
T_NPC = 7.5      # segundos que a gaveta fica aberta quando o NPC chega (o NPC fica de 8 a 14 s no arquivo)

MOTOR = r"""
/* [04/12 · gavetas] arquivo de aço (asset-232): a gaveta de cima (NPCs) e a de baixo (jogadores) deslizam %ABRE% m */
const hcGavetasEstado=new Map(),HC_GAV={abre:%ABRE%,tAbre:%T_ABRE%,tNpc:%T_NPC%};
function hcGavetaEhArquivo(p){const A=HC_CATALOG_BY_ID.get('asset-232')?.base,it=HC_CATALOG_BY_ID.get(p.catalogId),b=it?.base;
 if(!A||!b||!p.cloneMesh||b.length!==A.length||p.cloneMesh.length!==b.length)return false;
 for(const i of [0,6,600,b.length-6])if(Math.abs(b[i]-A[i])>1e-4)return false;return true;}
function hcGavetaPrepara(p){const b=HC_CATALOG_BY_ID.get(p.catalogId).base,m=p.cloneMesh;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,z0=1e9,z1=-1e9;
 for(let i=0;i<b.length;i+=6){x0=Math.min(x0,b[i]);x1=Math.max(x1,b[i]);y0=Math.min(y0,b[i+1]);y1=Math.max(y1,b[i+1]);z0=Math.min(z0,b[i+2]);z1=Math.max(z1,b[i+2]);}
 /* medidas do modelo original: 1,5 m de altura; gaveta de cima 1,106–1,466; de baixo 0,020–0,392; dentro de |z| ≤ 0,2885 de 0,32 */
 const H=y1-y0,cz=(z0+z1)/2,lz=(z1-z0)/2*(.2885/.32)+1e-4,fy=v=>y0+H*v/1.5,tol=H*.001;
 const faixa=(a,c)=>{const ya=fy(a)-tol,yc=fy(c)+tol,o=new Uint8Array(b.length/18);
  for(let t=0;t<o.length;t++){let ok=1;for(let k=0;k<3;k++){const i=t*18+k*6;if(b[i+1]<ya||b[i+1]>yc||Math.abs(b[i+2]-cz)>lz){ok=0;break;}}o[t]=ok;}return o;};
 const X=hcAfim(b,m);let fx=X[0],fyv=X[1],fz=X[2];const n=Math.hypot(fx,fyv,fz)||1;   /* para onde o +X do modelo (frente com puxadores) aponta no mundo */
 return {v:p.gpuVersion,cima:faixa(1.106,1.466),baixo:faixa(.020,.392),dir:[fx/n,fyv/n,fz/n],cima_a:0,baixo_a:0,cima_ate:0,baixo_ate:0,t:performance.now()/1000,out:new Float32Array(m.length),chave:'hcg-'+p.id,ver:''};}
function hcGavetaDe(andar,pid){const F=FLOORS[andar],p=F?.pieces?.find(q=>String(q.id)===String(pid)&&!q.deleted);if(!p||!hcGavetaEhArquivo(p))return null;let s=hcGavetasEstado.get(p);if(!s||s.v!==p.gpuVersion){s=hcGavetaPrepara(p);hcGavetasEstado.set(p,s);}return s;}
/* abre a gaveta ('cima' ou 'baixo') da peça por 'seg' segundos (depois fecha sozinha). seg 0 = fecha agora */
globalThis.hcGaveta=(andar,pid,qual,seg)=>{try{const s=hcGavetaDe(andar,pid);if(!s)return false;s[(qual==='baixo'?'baixo':'cima')+'_ate']=performance.now()/1000+(seg??HC_GAV.tNpc);return true;}catch(e){globalThis.__hcGavetaErro=String(e&&e.stack||e);return false;}};
/* caixa no mundo e frente do arquivo (para o clique do jogador) */
function hcGavetaPecaDe(andar,pid){const F=FLOORS[andar];return F?.pieces?.find(q=>String(q.id)===String(pid)&&!q.deleted)||null;}
globalThis.hcGavetaCaixa=(andar,pid)=>{const p=hcGavetaPecaDe(andar,pid),m=p?.cloneMesh;if(!m)return null;let c=[1e9,1e9,1e9,-1e9,-1e9,-1e9];
 for(let i=0;i<m.length;i+=6)for(let k=0;k<3;k++){if(m[i+k]<c[k])c[k]=m[i+k];if(m[i+k]>c[k+3])c[k+3]=m[i+k];}return c;};
globalThis.hcGavetaFrente=(andar,pid)=>{const s=hcGavetaDe(andar,pid),c=globalThis.hcGavetaCaixa(andar,pid);if(!s||!c)return null;let fx=s.dir[0],fz=s.dir[2];const n=Math.hypot(fx,fz)||1;fx/=n;fz/=n;
 const cx=(c[0]+c[3])/2,cz=(c[2]+c[5])/2,m=hcGavetaPecaDe(andar,pid).cloneMesh;let ext=0;for(let i=0;i<m.length;i+=6)ext=Math.max(ext,(m[i]-cx)*fx+(m[i+2]-cz)*fz);return {fx,fz,cx,cz,ext};};
/* lista os arquivos de aço do cenário: [[andar, id], ...] (para teste) */
globalThis.__hcGavetasLista=()=>FLOORS.flatMap((F,fi)=>(F.pieces||[]).filter(p=>!p.deleted&&hcGavetaEhArquivo(p)).map(p=>[fi,p.id,+(p.cx||0).toFixed(2),+(p.cz||0).toFixed(2)]));
/* NPC chegou a um lugar da rotina: se o lugar é um arquivo de aço, abre a gaveta de cima */
function hcGavetaChegou(l){if(l&&l.pid!=null)globalThis.hcGaveta(l.andar,l.pid,'cima',HC_GAV.tNpc);}
function hcGavetaDesenha(p){if(editState.on)return false;const s=hcGavetasEstado.get(p);if(!s)return false;
 if(s.v!==p.gpuVersion){hcGavetasEstado.delete(p);return false;}
 const agora=performance.now()/1000,dt=Math.min(.1,Math.max(0,agora-s.t));s.t=agora;const passo=dt/HC_GAV.tAbre;
 for(const q of ['cima','baixo']){const alvo=agora<s[q+'_ate']?1:0,a=s[q+'_a'];s[q+'_a']=alvo>a?Math.min(1,a+passo):Math.max(0,a-passo);}
 if(!s.cima_a&&!s.baixo_a)return false;   /* fechadas: desenho normal da peça */
 const ease=u=>u*u*(3-2*u),dc=ease(s.cima_a)*HC_GAV.abre,db=ease(s.baixo_a)*HC_GAV.abre,m=p.cloneMesh,o=s.out,D=s.dir;o.set(m);
 for(const [F,d] of [[s.cima,dc],[s.baixo,db]]){if(!d)continue;for(let t=0;t<F.length;t++)if(F[t])for(let k=0;k<3;k++){const i=t*18+k*6;o[i]+=D[0]*d;o[i+1]+=D[1]*d;o[i+2]+=D[2]*d;}}
 const e=limpezaGpu[s.chave]||(limpezaGpu[s.chave]={}),ver=dc.toFixed(4)+'|'+db.toFixed(4);
 drawCached(e,{gpuVersion:'g'+ver,cloneMesh:o},()=>o);return true;}
""".replace('%ABRE%', str(ABRE)).replace('%T_ABRE%', str(T_ABRE)).replace('%T_NPC%', str(T_NPC))


JOGADOR = r"""
/* [04/12 · gavetas] o jogador clica no arquivo de aço: anda até a frente, vira, se abaixa e a gaveta de baixo abre */
function hcGavHull(P){P=P.slice().sort((a,b)=>a.x-b.x||a.y-b.y);const cr=(o,a,b)=>(a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x),lo=[],up=[];
 for(const p of P){while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);}
 for(const p of P.reverse()){while(up.length>1&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);}return lo.slice(0,-1).concat(up.slice(0,-1));}
function hcJogGavCancela(){const G=globalThis.__hcJogGav;if(G&&G.aberta)globalThis.hcGaveta(G.andar,G.pid,'baixo',0);globalThis.__hcJogGav=null;}
function hcJogGavClique(p){try{if(editState.on||!['floor','work'].includes(state)||!globalThis.__hcGavetasLista)return false;
 for(const [andar,pid] of globalThis.__hcGavetasLista()){if(andar!==currentFloor)continue;const c=globalThis.hcGavetaCaixa(andar,pid);if(!c)continue;
  const P=[];for(const x of [c[0],c[3]])for(const y of [c[1],c[4]])for(const z of [c[2],c[5]])P.push(project({x,y,z}));
  if(!insidePolygon(p,hcGavHull(P)))continue;
  const F=globalThis.hcGavetaFrente(andar,pid);if(!F)continue;const alvo={x:F.cx+F.fx*(F.ext+.5),z:F.cz+F.fz*(F.ext+.5)};
  hcJogGavCancela();if(selectFloor(alvo)===false)return false;
  globalThis.__hcJogGav={andar,pid,alvo,ang:Math.atan2(-F.fx,-F.fz),fase:'indo',t0:npcTime,ult:npcTime,aberta:false};return true;}
}catch(e){}return false;}
function hcJogGavPose(body){const G=globalThis.__hcJogGav;if(!G)return null;
 if(G.andar!==currentFloor||editState.on){hcJogGavCancela();return null;}
 const dt=Math.min(.1,Math.max(0,npcTime-G.ult));G.ult=npcTime;const longe=Math.hypot(pos.x-G.alvo.x,pos.z-G.alvo.z);
 if(G.fase==='indo'){if(state==='floor'&&!path.length&&speed<.05){if(longe<.4)G.fase='virar';else if((G.parado=(G.parado||0)+dt)>1.5)hcJogGavCancela();}else G.parado=0;return null;}   /* parado longe da frente = não deu para chegar */
 if(path.length||state!=='floor'){hcJogGavCancela();return null;}   /* clicou em outro lugar */
 if(G.fase==='virar'){if(rotateTo(G.ang,dt)){G.fase='procurar';G.t0=npcTime;}body.carregar&&body.carregar('procurar');return null;}
 const t=npcTime-G.t0,pronto=body.carregar?body.carregar('procurar'):!!body.clips?.procurar;
 if(!pronto){G.t0=npcTime;return {clip:'idle',time:idleTime};}   /* sem o clipe (pleno/sênior) ou ainda carregando */
 if(!G.aberta&&t>=1.6){globalThis.hcGaveta(G.andar,G.pid,'baixo',9.2);G.aberta=true;}
 if(t>=(body.clips.procurar?.duration||14.4)){globalThis.__hcJogGav=null;return null;}
 return {clip:'procurar',time:t};}
"""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


def aplicar(h):
    assert '[04/12 · gavetas]' not in h, 'já tem as gavetas'
    assert 'function hcAndarDesenha(' in h and 'function hceChegou(' in h, 'aplicar depois dos bichos e do editor_dados'
    k = h.index('function desenharObjeto(')
    h = h[:k] + MOTOR + h[k:]
    h = _troca(h, '&&!hcAndarDesenha(p)){', '&&!hcAndarDesenha(p)&&!hcGavetaDesenha(p)){', 'laço das peças')
    # jogador: o clique no arquivo vem antes do clique no chão; a pose entra depois da do café
    k = h.index("canvas.addEventListener('pointerup',e=>{const r=canvas.getBoundingClientRect(),p={x:(e.clientX-r.left)/r.width")
    h = h[:k] + JOGADOR + h[k:]
    h = _troca(h, "if(activeRoom==='dados'&&insidePolygon(p,desk)){chooseDesk();return;}",
               "if(activeRoom==='dados'&&insidePolygon(p,desk)){chooseDesk();return;}if(hcJogGavClique(p))return;", 'clique no arquivo')
    h = _troca(h, "if(state==='work'&&cupTime>=0){clip='drink';time=Math.max(0,cupTime-.3);}",
               "if(state==='work'&&cupTime>=0){clip='drink';time=Math.max(0,cupTime-.3);}{const g=hcJogGavPose(body);if(g){clip=g.clip;time=g.time;anchor={x:pos.x,z:pos.z,angle};}}", 'pose do jogador')
    h = _troca(h, 'const T=VIDA_TIPOS[l.tipo]||{};if(T.efeito)hceEfeito(T.efeito,l);',
               'hcGavetaChegou(l);const T=VIDA_TIPOS[l.tipo]||{};if(T.efeito&&T.efeito!==\'gaveta\')hceEfeito(T.efeito,l);', 'chegada da rotina')
    return h


if __name__ == '__main__':
    import sys
    src, dst = sys.argv[1:3]
    h = open(src, encoding='utf-8').read()
    h = aplicar(h)
    open(dst, 'w', encoding='utf-8', newline='').write(h)
    print('ok', len(h))
