"""1.7.1 #50: assinatura "Criado por David Boneli" no canto de baixo da tela "Toque para começar".
Fica dentro de .ab-inicio, então some junto quando o vídeo começa."""
from hcmod import trocar

CSS = "#hc-abertura .ab-autor{position:absolute;right:50px;bottom:20px;font-size:16px;letter-spacing:.3px;color:#e2e8f0;opacity:.85}   /* [1.7.1] #50 */\n"


def aplicar(h):
    h = trocar(h, "#hc-abertura .ab-pular{position:absolute;", CSS + "#hc-abertura .ab-pular{position:absolute;", 'abertura css')
    return trocar(h, "inicio.append(logo,tocar,dica);", "const autor=document.createElement('div');autor.className='ab-autor';autor.textContent='Criado por David Boneli';inicio.append(logo,tocar,dica,autor);", 'abertura autor')
