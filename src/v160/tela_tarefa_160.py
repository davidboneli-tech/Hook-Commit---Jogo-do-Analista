"""Teste da 1.5.0 · item 5 (18/12/2026): tela da tarefa no modelo 1 ("VS Code"), escolhido pelo David.

Antes: faixa no alto com o pedido e o "Modelo de resposta" (letra pequena, caixas espremidas)
e o editor embaixo, com um vazio grande à direita de Rodar/Entregar.
Agora (01_documentacao/modelos_tela_tarefa/modelo_1_vscode.png):
- explorador à esquerda, com "← Tarefas" no alto e a dica da Helena embaixo;
- editor e SAÍDA/TABELA/PROBLEMAS no meio, ocupando a altura toda;
- coluna à direita com o título, quem pediu, o pedido e o modelo de resposta, em letra maior;
- o botão 📋 da barra da esquerda esconde/mostra essa coluna (antes escondia a faixa).
"""
import hcmod

# editor.js (computador_120): a faixa vira a coluna da direita, dentro do editor
FAIXA_A = "for(const el of [ws.querySelector('.hc-tarefa-pedido'),ws.querySelector('.hc-ex-modelo')])if(el)faixa.append(el);"
FAIXA_B = (FAIXA_A +
    "faixa.className='hcv-lado';{const cab=ws.querySelector('.hc-tarefa-cab');"   # [teste 1.5.0 #5] modelo 1
    "if(cab){const t=document.createElement('div');t.className='hcv-lado-cab';const h=cab.querySelector('h1'),s=cab.querySelector('small');"
    "if(h){const x=document.createElement('h2');x.textContent=h.textContent;t.append(x);}if(s)t.append(s);faixa.prepend(t);"
    "const vol=cab.querySelector('button');if(vol){vol.classList.add('hcv-voltar');v.querySelector('.hcv-exp').prepend(vol);}cab.style.display='none';}}")

INSERE_A = "const grade=sec.closest('.hc-tarefa-grade');const ancora=grade||sec;ancora.parentNode.insertBefore(faixa,ancora);ancora.parentNode.insertBefore(v,ancora);"
INSERE_B = ("const grade=sec.closest('.hc-tarefa-grade');const ancora=grade||sec;"
    "v.insertBefore(faixa,v.querySelector('.hcv-status'));ancora.parentNode.insertBefore(v,ancora);")   # [teste 1.5.0 #5]

# pergunta "E o que esse número quer dizer?" (A/B/C): sai da SAÍDA (espremida) e vai para a coluna do pedido
INTERP_A = "const interp=ws.querySelector('.hc-ex-interp');if(interp)v.querySelector('[data-hcv-pane=\"saida\"]').append(interp);"
INTERP_B = "const interp=ws.querySelector('.hc-ex-interp');if(interp)faixa.append(interp);"   # [teste 1.5.0 #5]

# CSS: entra logo depois do CSS da etapa 2 da 1.5.0
ANCORA = "html body.workstation .hc-campaign-workspace .hcv-faixa{max-height:none!important;overflow:visible!important;color:#2b3046!important}\n"
CSS = """/* [teste 1.5.0 #5] tela da tarefa no modelo 1 (VS Code): pedido na coluna da direita */
:is(.hcv-modo,.hcv-form) .hcv{--exp:200px;--lado:minmax(320px,30%);grid-template-columns:48px var(--exp) minmax(0,1fr) var(--lado)!important}
:is(.hcv-modo,.hcv-form) .hcv.sem-exp{--exp:0px}:is(.hcv-modo,.hcv-form) .hcv:has(.hcv-lado.fechada){--lado:0px}
:is(.hcv-modo,.hcv-form) .hcv>.hcv-ativ{grid-column:1}:is(.hcv-modo,.hcv-form) .hcv>.hcv-exp{grid-column:2}:is(.hcv-modo,.hcv-form) .hcv>.hcv-dir{grid-column:3}
:is(.hcv-modo,.hcv-form) .hcv>.hcv-lado{grid-column:4;grid-row:1}:is(.hcv-modo,.hcv-form) .hcv>.hcv-status{grid-column:1/-1}
.hcv-lado{background:#fbf8f1;color:#26323d;overflow:auto;min-height:0;border-left:1px solid #2b2b2b;padding:14px 18px 18px;display:flex;flex-direction:column;gap:12px;font-family:'Lexend','Segoe UI',sans-serif}
.hcv-lado.fechada{display:none}
@media (max-width:1200px){:is(.hcv-modo,.hcv-form) .hcv{--exp:150px;--lado:minmax(250px,28%)}.hcv-lado{padding:12px 14px 14px}}
/* [teste 1.5.0 #5] Entrega: campos curtos lado a lado; a conclusão continua uma caixa inteira */
html body.workstation .hcv-form #hc-campaign-answer{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px 16px;align-items:start}
html body.workstation .hcv-form #hc-campaign-answer>label{margin:0!important;display:grid!important;grid-row:span 3;grid-template-rows:subgrid;row-gap:4px;align-items:end}
html body.workstation .hcv-form #hc-campaign-answer>label:has(textarea){grid-row:span 2;align-items:start}
html body.workstation .hcv-form #hc-campaign-answer>label:has(textarea),html body.workstation .hcv-form #hc-campaign-answer>:not(label){grid-column:1/-1}
/* [teste 1.5.0 #5] "Usar 380 em:": o número em vermelho (antes quase não aparecia) */
html body.workstation main.main .hc-campaign-workspace .hc-escolha>span>b{color:#c62828!important;font-weight:800}
html body.workstation :is(.hcv-modo,.hcv-form) .hcv-ed :is(textarea,pre,.hcv-num){font-size:16px!important;line-height:26px!important}
html body.workstation :is(.hcv-modo,.hcv-form) .hcv-pane,html body.workstation :is(.hcv-modo,.hcv-form) .hcv-pane pre,html body.workstation :is(.hcv-modo,.hcv-form) #hc-codigo-resultado pre{font-size:15.5px!important;line-height:1.6!important}
html body.workstation .hcv-lado .hc-ex-interp{margin:0!important;padding:12px!important;background:#fff4d6!important;border:1px solid #f0d58a!important;border-radius:10px!important;gap:8px;font-size:14.5px;line-height:1.5}
html body.workstation .hcv-lado .hc-ex-interp strong{font-size:15px;color:#5a3d0a}
html body.workstation .hcv-lado .hc-ex-interp p{color:#3b3320!important}
html body.workstation main.main .hc-campaign-workspace .hcv .hcv-lado .hc-ex-interp button{background:#fff!important;background-image:none!important;border:1px solid #e3c98a!important;box-shadow:none!important;font-weight:500!important;font-size:14px!important;line-height:1.45!important;padding:9px 11px!important;color:#26323d!important}
html body.workstation main.main .hc-campaign-workspace .hcv .hcv-lado .hc-ex-interp button.escolhida{border:2px solid #d9822b!important;background:#ffe9c4!important}
.hcv-lado-cab h2{font-size:18px;line-height:1.3;margin:0 0 4px;color:#1f2a36}
.hcv-lado-cab small{display:block;font-size:12.5px;line-height:1.4;color:#7a6a4c;letter-spacing:.02em}
html body.workstation .hcv-lado>*{margin:0!important}
html body.workstation .hcv-lado .hc-tarefa-pedido{font-size:15.5px!important;line-height:1.6!important;color:#26323d!important;background:none!important;border:0!important;padding:0 0 12px!important;border-bottom:1px solid #e8dfcc!important;border-radius:0!important;box-shadow:none!important;max-height:none!important;-webkit-line-clamp:unset!important;overflow:visible!important;display:block!important}
html body.workstation .hcv-lado .hc-ex-modelo{display:flex!important;flex-direction:column;gap:10px;font-size:14.5px!important;line-height:1.5!important;color:#26323d!important;background:none!important;border:0!important;padding:0!important;box-shadow:none!important}
.hcv-lado .hc-ex-modelo>strong{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#8a7b5b}
html body.workstation .hcv-lado .hc-ex-modelo>code,html body.workstation .hcv-lado .hc-ex-modelo>pre{display:block;white-space:pre-wrap;background:#22282f!important;color:#e6edf3!important;border-radius:8px;padding:10px 12px!important;font-size:14.5px!important;line-height:1.6;font-family:Consolas,'Cascadia Mono',monospace;margin:0}
html body.workstation .hcv-lado .hc-ex-modelo span code{background:#efe6d2!important;color:#3b3320!important;padding:1px 5px;border-radius:4px;font-size:13.5px!important}
html body.workstation .hcv-lado .hc-ex-passo{display:block;background:#fff4d6!important;border:1px solid #f0d58a!important;border-radius:8px;padding:10px 12px!important;font-size:14px!important;line-height:1.5!important;color:#3b3320!important}
.hcv-modo:not(.hcv-form) .hcv{min-height:0!important}
html body.workstation section.hcv-modo:not(.hcv-form){overflow:hidden!important}
.hcv-modo .hcv-corpo{flex:1.5 1 0!important}
.hcv-modo .hcv-painel{flex:1 1 0!important;min-height:150px!important}
html body.workstation main.main .hc-campaign-workspace .hcv .hcv-exp button.hcv-voltar{align-self:stretch;margin:0 0 10px!important;background:#2f3a46!important;color:#e6edf3!important;border:1px solid #3d4a57!important;border-radius:8px!important;font-size:13px!important;padding:7px 10px!important;text-align:left;box-shadow:none!important}
"""


def aplicar(h):
    h = hcmod.trocar(h, FAIXA_A, FAIXA_B, 'teste 1.5.0 #5 coluna do pedido')
    h = hcmod.trocar(h, INSERE_A, INSERE_B, 'teste 1.5.0 #5 coluna dentro do editor')
    h = hcmod.trocar(h, INTERP_A, INTERP_B, 'teste 1.5.0 #5 pergunta A/B/C na coluna do pedido')
    h = hcmod.trocar(h, ANCORA, ANCORA + CSS, 'teste 1.5.0 #5 CSS do modelo 1')
    return h
