"""Objetos que andam sozinhos (01/12/2026, pedido do David: o ratinho no depósito).
Um objeto do catálogo com o movimento "🐭 Andar pela sala" (mov.tipo = 'andar') passeia em volta de onde foi colocado:
anda até um ponto sorteado dentro do raio, para, "cheira" e escolhe outro ponto. Sem colisão: use um raio que caiba num pedaço livre do chão.
- O editor (ou o jogo) preenche globalThis.__hcAndantes = {'<nome do andar>|<id da peça>': {raio (m), vel (1 = normal), frente (graus)}}.
- 'frente' corrige para onde o focinho do modelo aponta (0 = +Z do modelo).
- No editor, a peça selecionada fica parada no lugar dela, para dar para mexer.
uso como módulo: h = bichos_motor.patch_motor(h)"""

MOTOR = r"""
/* [01/12 · bichos] objetos que andam pela sala (mov.tipo 'andar'). globalThis.__hcAndantes = {'<andar>|<id>':{raio,vel,frente}}
   [v23] item.quadros (do .glb): animação tocada quando ele para (o ratinho cheira e olha em volta) */
const hcAndantesEstado=new Map();globalThis.__hcAndantesVer=()=>[...hcAndantesEstado.values()].map(s=>({x:+s.x.toFixed(3),z:+s.z.toFixed(3),h:+s.h.toFixed(2),w:+(s.w||0).toFixed(2),q:s.q?1:0}));
function hcAfim(B,W){/* mínimos quadrados: W ≈ A·B + t (peça: escala, giro e posição) */const N=new Float64Array(16),Y=new Float64Array(12);
 for(let i=0;i<B.length;i+=6){const v=[B[i],B[i+1],B[i+2],1];for(let r=0;r<4;r++){for(let c=0;c<4;c++)N[r*4+c]+=v[r]*v[c];for(let k=0;k<3;k++)Y[r*3+k]+=v[r]*W[i+k];}}
 for(let c=0;c<4;c++){let m=c;for(let r=c+1;r<4;r++)if(Math.abs(N[r*4+c])>Math.abs(N[m*4+c]))m=r;for(let k=0;k<4;k++){const x=N[c*4+k];N[c*4+k]=N[m*4+k];N[m*4+k]=x;}for(let k=0;k<3;k++){const x=Y[c*3+k];Y[c*3+k]=Y[m*3+k];Y[m*3+k]=x;}
  const d=N[c*4+c]||1e-12;for(let r=0;r<4;r++){if(r===c)continue;const f=N[r*4+c]/d;for(let k=0;k<4;k++)N[r*4+k]-=f*N[c*4+k];for(let k=0;k<3;k++)Y[r*3+k]-=f*Y[c*3+k];}}
 const X=new Float64Array(12);for(let r=0;r<4;r++)for(let k=0;k<3;k++)X[r*3+k]=Y[r*3+k]/(N[r*4+r]||1e-12);return X;}   /* linhas: x,y,z,1 → colunas da saída */
function hcAndarDesenha(p){const A=globalThis.__hcAndantes;if(!A)return false;const F=FLOORS[currentFloor],c=A[(F.name||'')+'|'+p.id];if(!c)return false;
 if(editState.on&&(editState.sel===p||editState.drag))return false;   /* selecionado: parado no lugar, para editar */
 const agora=performance.now()/1000;let s=hcAndantesEstado.get(p);const item=HC_CATALOG_BY_ID.get(p.catalogId)||CATALOG.find(i=>i.id===p.catalogId),Q=item?.quadros;   /* .glb importado depois não está no mapa */
 if(!s||s.v!==p.gpuVersion){const m=p.cloneMesh;let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9,y0=1e9;
  for(let i=0;i<m.length;i+=6){if(m[i]<x0)x0=m[i];if(m[i]>x1)x1=m[i];if(m[i+2]<z0)z0=m[i+2];if(m[i+2]>z1)z1=m[i+2];if(m[i+1]<y0)y0=m[i+1];}
  const cx=(x0+x1)/2,cz=(z0+z1)/2,base=new Float32Array(m.length);
  for(let i=0;i<m.length;i+=6){base[i]=m[i]-cx;base[i+1]=m[i+1]-y0;base[i+2]=m[i+2]-cz;base[i+3]=m[i+3];base[i+4]=m[i+4];base[i+5]=m[i+5];}
  const [rx,rz]=rotXZ(0,1,p.rot||0),f0=Math.atan2(rx,rz)+(c.frente||0)*Math.PI/180;
  const q=Q&&item.base?.length===m.length&&Q.pares.length===m.length/3?{X:hcAfim(item.base,m),out:new Float32Array(m.length)}:null;
  s={v:p.gpuVersion,cx,cz,y0,base,f0,q,w:0,ti:0,x:s?.x||0,z:s?.z||0,h:s?.h??f0,alvo:null,espera:.5+Math.random(),t:agora,chave:'hca-'+p.id};hcAndantesEstado.set(p,s);}
 const dt=Math.min(.05,Math.max(0,agora-s.t));s.t=agora;const r=Math.max(.05,c.raio||.8),vel=c.vel||1;let anda=0;
 if(Math.hypot(s.x,s.z)>r+.05){s.x*=r/Math.hypot(s.x,s.z);s.z*=r/Math.hypot(s.x,s.z);s.alvo=null;}   /* o raio diminuiu */
 if(!s.alvo){s.espera-=dt;if(s.espera<=0){const a=Math.random()*Math.PI*2,d=Math.sqrt(Math.random())*r;s.alvo={x:Math.sin(a)*d,z:Math.cos(a)*d};}}
 else{const dx=s.alvo.x-s.x,dz=s.alvo.z-s.z,d=Math.hypot(dx,dz);
  if(d<.015){s.alvo=null;s.espera=s.q?2+Math.random()*5:.6+Math.random()*2.4;s.ti=0;}
  else if(s.w<.05){const qh=Math.atan2(dx,dz),dif=Math.atan2(Math.sin(qh-s.h),Math.cos(qh-s.h));s.h+=Math.max(-dt*6,Math.min(dt*6,dif));
   anda=Math.max(0,Math.cos(dif));const passo=Math.min(d,.24*vel*anda*dt);s.x+=Math.sin(s.h)*passo;s.z+=Math.cos(s.h)*passo;}}
 /* animação: entra devagar quando ele para, sai antes de ele andar */
 let malha=s.base;
 if(s.q){s.w=Math.max(0,Math.min(1,s.w+(s.alvo?-dt*4:dt*2.5)));
  if(s.w>0){s.ti+=dt;const X=s.q.X,o=s.q.out,b=s.base,P=Q.pares,Fq=Q.F,V=Q.verts*3,M=Q.M,k=s.ti*Q.fps,f=Math.floor(k)%Q.n,g=(f+1)%Q.n,u=k-Math.floor(k),w=s.w,e=Q.esc;
   for(let i=0,j=0;i<o.length;i+=6,j+=2){const a=P[j]*3,bb=P[j+1]*3;let v=[0,0,0];
    for(let n=0;n<3;n++)v[n]=((Fq[f*V+a+n]+Fq[f*V+bb+n])*(1-u)+(Fq[g*V+a+n]+Fq[g*V+bb+n])*u)/2;
    const x=M[0]*v[0]+M[4]*v[1]+M[8]*v[2]+M[12],y=M[1]*v[0]+M[5]*v[1]+M[9]*v[2]+M[13],z=M[2]*v[0]+M[6]*v[1]+M[10]*v[2]+M[14];
    const lx=(x-Q.cx)*e,ly=(y-Q.y0)*e,lz=(z-Q.cz)*e;
    const wx=X[0]*lx+X[3]*ly+X[6]*lz+X[9]-s.cx,wy=X[1]*lx+X[4]*ly+X[7]*lz+X[10]-s.y0,wz=X[2]*lx+X[5]*ly+X[8]*lz+X[11]-s.cz;
    o[i]=b[i]+(wx-b[i])*w;o[i+1]=b[i+1]+(wy-b[i+1])*w;o[i+2]=b[i+2]+(wz-b[i+2])*w;o[i+3]=b[i+3];o[i+4]=b[i+4];o[i+5]=b[i+5];}
   malha=o;}}
 const pulo=anda>.2?.003*Math.abs(Math.sin(agora*22*vel)):(s.alvo||s.q?0:.0012*Math.max(0,Math.sin(agora*9)));   /* passinho; parado, cheira */
 const th=s.h-s.f0;limpezaGpu[s.chave]||(limpezaGpu[s.chave]={});
 if(malha!==s.base){const e=limpezaGpu[s.chave];e.anim=(e.anim||0)+1;if(!e.saida||e.saida.length!==malha.length)e.saida=new Float32Array(malha.length);
  drawCached(e,{gpuVersion:'a'+e.anim,cloneMesh:malha},()=>malhaNoMundo(malha,{x:s.cx+s.x,y:s.y0,z:s.cz+s.z},[0,1,0],[Math.sin(th),0,Math.cos(th)],e.saida));}
 else desenharObjeto(s.chave,s.base,{x:s.cx+s.x,y:s.y0+pulo,z:s.cz+s.z},[0,1,0],[Math.sin(th),0,Math.cos(th)]);return true;}
"""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


def patch_motor(h):
    assert '[01/12 · bichos]' not in h, 'já tem os bichos'
    k = h.index('function desenharObjeto(')
    h = h[:k] + MOTOR + h[k:]
    return _troca(h, "for(const p of F.pieces||[])if(p.cloneMesh&&!p.deleted&&!isEditorHidden(p)){",
                  "for(const p of F.pieces||[])if(p.cloneMesh&&!p.deleted&&!isEditorHidden(p)&&!hcAndarDesenha(p)){", 'drawCopies')


if __name__ == '__main__':
    import sys
    src, dst = sys.argv[1:3]
    h = open(src, encoding='utf-8').read()
    h = patch_motor(h)
    open(dst, 'w', encoding='utf-8', newline='').write(h)
    print('ok', len(h))
