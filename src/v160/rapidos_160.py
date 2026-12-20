"""Itens rápidos do teste da 1.5.0 (19/12/2026, "Pode começar pelos rápidos").

1. Relógio no computador (item 1 de teste_1.5.0_david.md): o relógio parava enquanto o computador estava aberto,
   e por isso dava para fazer o júnior inteiro num dia de jogo. Agora, no computador, ele anda pela metade
   (1 minuto real = 10 minutos do jogo; fora do computador continua 20). Menus, diálogos e aba escondida seguem pausando.
2. Balão do tour cortado (item 8): no mini-tour do Painel BI, o balão da Renata usava altura fixa (220 px) e
   não desfazia o zoom do computador. Agora mede o balão de verdade: fica embaixo do alvo; se não couber, em cima;
   se nada couber, encostado na borda, sempre dentro da tela. Vale para o mini-tour do BI, para o aviso
   "Seu presente de pleno" e para as dicas de primeira vez (Python, SQL).
3. Computador fechando sozinho (visto no teste de 18/12): o botão do "O que fazer agora" mostra uma ação,
   mas no clique o jogo recalculava e, se tivesse mudado (cena, pedido pessoal, promoção), fechava o computador.
   Agora o botão diz o que mostrou; se mudou, o computador não fecha e o quadro é redesenhado com a ação nova.
Save no mesmo formato.
"""
import hcmod

# 1. relógio ---------------------------------------------------------------
RELOGIO_A = ("if(root.hcWorkday&&!document.hidden&&!root.hcPauseGame&&!root.hcComputerOpen&&!document.querySelector('dialog[open]')"
             "&&!root.classList.contains('hc-edit-mode')&&mount()){elapsed=root.hcWorkday.advance(elapsed,seconds);")
RELOGIO_B = ("if(root.hcWorkday&&!document.hidden&&!root.hcPauseGame&&!document.querySelector('dialog[open]')"
             "&&!root.classList.contains('hc-edit-mode')&&mount()){elapsed=root.hcWorkday.advance(elapsed,root.hcComputerOpen?seconds/2:seconds);")
TITULO_A = "1 minuto real corresponde a 20 minutos do jogo. Pausa no computador, nos menus e fora da aba."
TITULO_B = "1 minuto real corresponde a 20 minutos do jogo (no computador, 10). Pausa nos menus e fora da aba."

# 2. balões ----------------------------------------------------------------
POE = r"""function hcbPoe(d,r,modo){   /* [1.6.0] o balão nunca sai da tela: embaixo do alvo; se não couber, em cima; senão, na borda */
  const z=parseFloat(getComputedStyle(document.documentElement).zoom)||1;d.style.zoom=String(1/z);
  const W=innerWidth,H=innerHeight,b=d.getBoundingClientRect(),w=b.width,h=b.height,M=12;let x,y;
  if(!r){x=(W-w)/2;y=(H-h)/2;}
  else if(modo==='lado'){x=r.right+24;if(x+w>W-M)x=r.left-w-24;y=Math.min(r.top,H-h-M);}
  else{x=Math.min(r.left+20,W-w-M);y=r.bottom+12;if(y+h>H-M){y=r.top-12-h;if(y<M)y=H-h-M;}}
  d.style.left=Math.max(M,x)+'px';d.style.top=Math.max(M,y)+'px';}
 function miniTour(el,i=0){"""
TOUR_A = ("document.body.append(d);const r=alvo?.getBoundingClientRect();if(r){d.style.top=Math.min(innerHeight-220,r.bottom+12)+'px';"
          "d.style.left=Math.max(16,Math.min(innerWidth-476,r.left+20))+'px';}")
TOUR_B = "document.body.append(d);hcbPoe(d,alvo?.getBoundingClientRect(),'perto');"
PRESENTE_A = "document.body.append(d);d.style.top=Math.max(16,r.top)+'px';d.style.left=(r.right+24)+'px';"
PRESENTE_B = "document.body.append(d);hcbPoe(d,r,'lado');"
DICA_A = ("const W=innerWidth;if(alvo){const r=alvo.getBoundingClientRect();dica.style.top=(r.bottom+14)+'px';"
          "dica.style.left=Math.max(16,Math.min(W-456,r.right-440))+'px';dica.classList.add('seta');}")
DICA_B = ("const W=innerWidth,H=innerHeight;if(alvo){const r=alvo.getBoundingClientRect(),h=dica.getBoundingClientRect().height;"
          "let y=r.bottom+14;dica.classList.add('seta');if(y+h>H-12){y=Math.max(12,r.top-14-h);dica.classList.remove('seta');}"   # [1.6.0] não sai por baixo
          "dica.style.top=y+'px';dica.style.left=Math.max(16,Math.min(W-456,r.right-440))+'px';}")

# 3. computador fechando ---------------------------------------------------
ACAO_A = "function painelAcao(){\n const a=painelComputador().agora;"
ACAO_B = ("function painelAcao(esperado){\n const a=painelComputador().agora;\n"
          " if(esperado&&a.tipo!==esperado&&(a.tipo==='promo'||a.tipo==='pedido'||a.tipo==='cena'))return null;"
          "   /* [1.6.0] o quadro mudou depois de desenhado: não fecha o computador, só redesenha */")
BOTAO_A = '<button type="button" class="hcd-btn" data-hcd-agora>${esc(a.botao)}</button>'
BOTAO_B = '<button type="button" class="hcd-btn" data-hcd-agora data-hcd-tipo="${esc(a.tipo)}">${esc(a.botao)}</button>'
CLIQUE_A = "if(t.hasAttribute('data-hcd-agora')){let r=null;try{r=camp()?.painelAcao?.();}catch{}if(r)abrir(r);return;}"
CLIQUE_B = ("if(t.hasAttribute('data-hcd-agora')){let r=null;try{r=camp()?.painelAcao?.(t.dataset.hcdTipo);}catch{}"
            "if(r)abrir(r);else setTimeout(()=>pintar(true),60);return;}")


def aplicar(h):
    h = hcmod.trocar(h, RELOGIO_A, RELOGIO_B, 'relógio anda no computador')
    h = hcmod.trocar(h, TITULO_A, TITULO_B, 'dica do relógio')
    h = hcmod.trocar(h, " function miniTour(el,i=0){", " " + POE, 'balão: função que posiciona')
    h = hcmod.trocar(h, TOUR_A, TOUR_B, 'balão: mini-tour do BI')
    h = hcmod.trocar(h, PRESENTE_A, PRESENTE_B, 'balão: presente de pleno')
    h = hcmod.trocar(h, DICA_A, DICA_B, 'balão: dicas de 1ª vez')
    h = hcmod.trocar(h, ACAO_A, ACAO_B, 'painel: ação esperada')
    h = hcmod.trocar(h, BOTAO_A, BOTAO_B, 'painel: botão diz o tipo')
    h = hcmod.trocar(h, CLIQUE_A, CLIQUE_B, 'painel: clique não fecha à toa')
    return h
