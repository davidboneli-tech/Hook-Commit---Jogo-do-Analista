"""1.7.0 · parte 4 · som (item 1 de teste_1.6.0_david.md): "o som deve ter um controle mais fino".
O controle andava de 5 em 5% e mexia direto no volume: 5% ainda era alto e o passo seguinte já era o mudo.
Agora vai de 0 a 100, de 1 em 1, com o número ao lado, e segue o ouvido: volume = (posição/100)². Assim 10 na tela
é 1% do volume e 1 é quase nada. O que está salvo continua sendo o volume; só a posição do controle muda,
então quem já ajustou ouve o mesmo som de antes. Save no mesmo formato."""
import hcmod

A = ("range.type='range';range.min=0;range.max=1;range.step=.05;range.value=state.audio[k];range.oninput=()=>{transaction(()=>state.audio[k]=Number(range.value));"
     "try{root.hcSom?.volumes({efeitos:state.audio.effects,ambiente:state.audio.ambient});}catch{}};row.append(range);d.append(row);}")
B = ("range.type='range';range.min=0;range.max=100;range.step=1;range.value=Math.round(Math.sqrt(Math.max(0,state.audio[k]||0))*100);"
     "const num=el('output',''),mostra=()=>{num.textContent=Number(range.value)?range.value+'%':'mudo';};num.style.cssText='display:inline-block;min-width:3.4em;text-align:right;font-variant-numeric:tabular-nums;';mostra();row.style.cssText='display:grid;grid-template-columns:12em minmax(0,1fr) 3.6em;align-items:center;gap:10px;';range.style.width='100%';"
     "range.oninput=()=>{mostra();transaction(()=>state.audio[k]=(Number(range.value)/100)**2);"
     "try{root.hcSom?.volumes({efeitos:state.audio.effects,ambiente:state.audio.ambient});}catch{}};row.append(range,num);d.append(row);}   /* [1.7.0] #1 */")
# a troca de faixa só apagava a música aos poucos acima de 2%: com volumes baixos vale abaixo disso também
C = "if(MUS.el&&MUS.vol>.02){MUS.vol=Math.max(0,MUS.vol-.12)"
D = "if(MUS.el&&MUS.vol>.0005){MUS.vol=Math.max(0,MUS.vol-.12)"
E = "if(alvoVol===0&&MUS.vol<.01&&!MUS.el.paused)"
F = "if(alvoVol===0&&MUS.vol<.0005&&!MUS.el.paused)"


def aplicar(h):
    h = hcmod.trocar(h, A, B, '#1 volume fino')
    h = hcmod.trocar(h, C, D, '#1 música baixa some aos poucos')
    return hcmod.trocar(h, E, F, '#1 música baixa não corta')
