(async()=>{const w=ms=>new Promise(s=>setTimeout(s,ms));[...document.querySelectorAll('button')].find(b=>/Próximo dia/.test(b.textContent)&&b.offsetParent)?.click();await w(3000);
const R=document.getElementById('hc-integrated');const f=document.querySelector('.hc-computer-overlay iframe');f.contentWindow.hcDesk.abrir('analysis');await w(3000);
const d=f.contentDocument;return JSON.stringify({hcv:!!d.querySelector('.hcv'),err:d.title});})()
