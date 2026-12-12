/* Contador de memória injetado no começo do index.html de uma CÓPIA de teste (injeta.py). Nunca vai na build.
   __hcReg: blocos de dados (typed arrays) >= 256 KB, com quem criou. __hcRegSum() resume os vivos.
   __hcGL: buffers e texturas vivos na placa de vídeo (WebGL). __hcGLSum() resume. */
(()=>{const reg=globalThis.__hcReg=[];const seen=new WeakSet();
for(const T of ['Float32Array','Int16Array','Uint8Array','Uint16Array','Uint32Array','Int8Array','Int32Array','Float64Array','Uint8ClampedArray']){const C=globalThis[T];
globalThis[T]=new Proxy(C,{construct(t,a,nt){const o=Reflect.construct(t,a,nt===globalThis[T]?t:nt);try{const b=o.buffer;if(b.byteLength>=(globalThis.__hcMin||262144)&&!seen.has(b)){seen.add(b);reg.push({w:new WeakRef(b),n:b.byteLength,t:T,s:(new Error).stack.split('\n').slice(2,5).map(x=>x.trim().replace(/\(?(data:|blob:|https?:)[^)]*\)?/,'').slice(0,60)).join(' | ')})}}catch{}return o}});}
globalThis.__hcRegSum=()=>{const by={};let tot=0,alive=0;for(const r of reg){const b=r.w.deref();tot+=r.n;if(!b||b.detached)continue;alive+=b.byteLength;const k=r.t+' '+r.s.split(' | ')[0];by[k]=(by[k]||0)+b.byteLength;}
return {criadosMB:tot/1e6|0,vivosMB:alive/1e6|0,top:Object.entries(by).sort((a,b)=>b[1]-a[1]).slice(0,8).map(([k,v])=>[v/1e6|0,k])}};
const G=globalThis.__hcGL={buf:new Map(),tex:new Map()};const orig=HTMLCanvasElement.prototype.getContext;
HTMLCanvasElement.prototype.getContext=function(t,...a){const gl=orig.call(this,t,...a);if(!gl||gl.__hv||!/webgl/.test(t))return gl;gl.__hv=1;
 const bb=new Map(),bt=new Map();let unit=0;const w=(f,fn)=>{const o=gl[f];if(!o)return;gl[f]=function(...x){const r=o.apply(this,x);try{fn(x,r)}catch{}return r}};
 w('bindBuffer',x=>bb.set(x[0],x[1]));w('bufferData',x=>{const b=bb.get(x[0]);if(b)G.buf.set(b,typeof x[1]==='number'?x[1]:(x[1]?.byteLength||0));});
 w('deleteBuffer',x=>G.buf.delete(x[0]));w('activeTexture',x=>unit=x[0]);w('bindTexture',x=>bt.set(unit+':'+x[0],x[1]));
 w('texImage2D',x=>{const k=bt.get(unit+':'+x[0]);let W,H;if(typeof x[3]==='number'&&x.length>=8){W=x[3];H=x[4]}else{const s=x[x.length-1];W=s?.naturalWidth||s?.videoWidth||s?.width||0;H=s?.naturalHeight||s?.videoHeight||s?.height||0}if(k&&(x[1]|0)===0)G.tex.set(k,W*H*4*1.33);});
 w('deleteTexture',x=>G.tex.delete(x[0]));return gl;};
globalThis.__hcGLSum=()=>{let b=0,t=0;for(const v of G.buf.values())b+=v;for(const v of G.tex.values())t+=v;return {buffers:G.buf.size,bufMB:b/1e6|0,texturas:G.tex.size,texMB:t/1e6|0}};})();
