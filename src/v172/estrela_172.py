"""1.7.2 · estrelinha da entrega aprovada sem o primeiro segundo (David, 01/01/2027). Imagem e som começam no segundo 1;
a caixa só aparece quando o vídeo já está no ponto, para não piscar o começo (mesmo que o vídeo demore a carregar)."""
from hcmod import trocar


def aplicar(h):
    h = trocar(h, "setTimeout(fim,6000);\n v.play().catch(()=>{v.muted=true;v.play().catch(()=>{caixa.textContent='★';",
                  "setTimeout(fim,12000);   /* segurança: vídeo que nunca carrega */\n const ESTRELA_INICIO=1;let foi=false;caixa.style.visibility='hidden';\n"
                  " const toca=()=>{if(foi)return;foi=true;caixa.style.visibility='';setTimeout(fim,6000);v.play().catch(()=>{v.muted=true;v.play().catch(()=>{caixa.textContent='★';", 'estrela: começa no segundo 1')
    return trocar(h, "setTimeout(fim,1800);});});\n}",
                  "setTimeout(fim,1800);});});};\n v.addEventListener('seeked',toca,{once:true});v.addEventListener('loadedmetadata',()=>{try{v.currentTime=ESTRELA_INICIO;}catch{toca();}},{once:true});v.addEventListener('error',toca,{once:true});\n}", 'estrela: toca quando estiver no ponto')
