"""Estúdio de luz (pacote de 28/11/2026): luz de verdade no desenho do jogo.
- patch_motor(h): até 16 luzes por andar no shader. Cada luz clareia e tinge o que está perto (chão, paredes, móveis, pessoas).
    globalThis.__hcLuzes = [{x,y,z,r (alcance), cor:[r,g,b] 0..1, forca, tipo:'ponto'|'baixo', andar, pisca, fase}]
    globalThis.__hcAmbiente = 1 (normal) … 0.25 (escuro, para ver as luzes)
    globalThis.__hcPisca(modo, t, fase) → 0..1  (fixa, lento, rapido, respira, falha)
- patch_editor(h): expõe a câmera e o refreshGL para o editor escolher a parte do objeto com um clique."""


def _troca(h, a, b, nome):
    c = h.count(a)
    assert c == 1, (nome, c, a[:90])
    return h.replace(a, b)


SHADER_UNI = "uniform vec4 hcL[16];uniform vec4 hcLc[16];uniform float hcLn;uniform float hcAmb;"
SHADER_SOMA = ("col*=mix(hcAmb,1.,hcEm);vec3 hcAdd=vec3(0.);for(int i=0;i<16;i++){if(float(i)>=hcLn)break;vec4 L=hcL[i];vec4 C=hcLc[i];vec3 d=L.xyz-world;float dist=length(d);"
               "float f=clamp(1.-dist/max(L.w,.05),0.,1.);f*=f;if(C.w>.5)f*=smoothstep(.1,.75,d.y/max(dist,.001));hcAdd+=C.rgb*f;}"
               "col=col+(col*hcAdd*1.4+hcAdd*.16)*(1.-hcEm);")

PISCA = r"""
/* [luz] estúdio de luz: piscar e luzes no shader */
globalThis.__hcPisca=(m,t,f)=>{t+=f||0;if(m==='lento')return .55+.45*Math.sin(t*2.2);if(m==='rapido')return Math.sin(t*14)>0?1:.08;if(m==='respira')return .2+.8*Math.pow(.5+.5*Math.sin(t*1.3),2);
 if(m==='falha'){const k=Math.floor(t*9),r=Math.abs(Math.sin(k*12.9898+(f||0)*78.233)*43758.5453)%1;return r<.12?.05:r<.2?.5:1;}return 1;};
const hcLLoc=gl.getUniformLocation(prog,'hcL'),hcLcLoc=gl.getUniformLocation(prog,'hcLc'),hcLnLoc=gl.getUniformLocation(prog,'hcLn'),hcAmbLoc=gl.getUniformLocation(prog,'hcAmb'),hcLA=new Float32Array(64),hcLB=new Float32Array(64);
gl.uniform1f(hcAmbLoc,1);gl.uniform1f(hcLnLoc,0);
function hcLuzUniformes(){const L=globalThis.__hcLuzes||[],t=performance.now()/1000;let n=0;
 for(const l of L){if(n>=16)break;if((l.andar??0)!==currentFloor)continue;let k=l.forca??1;if(l.pisca&&l.pisca!=='fixa')k*=globalThis.__hcPisca(l.pisca,t,l.fase);if(!(k>.001))continue;
  hcLA[n*4]=l.x;hcLA[n*4+1]=l.y;hcLA[n*4+2]=l.z;hcLA[n*4+3]=l.r||2;hcLB[n*4]=l.cor[0]*k;hcLB[n*4+1]=l.cor[1]*k;hcLB[n*4+2]=l.cor[2]*k;hcLB[n*4+3]=l.tipo==='baixo'?1:0;n++;}
 gl.uniform4fv(hcLLoc,hcLA);gl.uniform4fv(hcLcLoc,hcLB);gl.uniform1f(hcLnLoc,n);gl.uniform1f(hcAmbLoc,globalThis.__hcAmbiente??1);}
"""


def patch_motor(h):
    t = _troca
    h = t(h, "uniform float floorGrid;uniform float floorLevel;void main(){", "uniform float floorGrid;uniform float floorLevel;" + SHADER_UNI + "void main(){", 'shader uniformes')
    h = t(h, "void main(){vec3 col=rgb;", "void main(){float hcEm=step(1.5,rgb.r);vec3 col=rgb-vec3(hcEm*2.);", 'shader acesa')
    h = t(h, "gl_FragColor=vec4(col,alpha);}';}", SHADER_SOMA + "gl_FragColor=vec4(col,alpha);}';}", 'shader soma')
    a = "gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));gl.useProgram(prog);"
    h = t(h, a, a + PISCA, 'uniformes js')
    a = "draw('floor',FLOORS[currentFloor].floorMesh||unifiedFloor(currentFloor));"
    h = t(h, a, "hcLuzUniformes();" + a, 'luzes por quadro')
    return h


def patch_editor(h):
    return _troca(h, 'root.hcEdit={', "root.hcEdit={hcCam:()=>({R:typeof cameraRight!=='undefined'?cameraRight:null,U:typeof cameraUp!=='undefined'?cameraUp:null,on:typeof CAML!=='undefined'&&!!CAML.on,eye:typeof CAML!=='undefined'?[CAML.x,CAML.y,CAML.z]:null,F:typeof CAML!=='undefined'?CAML.F:null}),refreshGL:fi=>{try{refreshGL(fi);}catch{}},", 'hcEdit luz')
