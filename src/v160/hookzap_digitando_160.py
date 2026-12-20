"""HookZap · resposta logo depois da escolha, com "escrevendo…" (pedido do David, 19/12/2026).

"Essas respostas no HookZap poderiam ser quase no mesmo momento da resposta... senão se perde no meio
de muitas mensagens. Também poderia colocar 'escrevendo...' para dar realismo, como no WhatsApp."

Antes: a resposta do colega entrava 7 minutos de jogo depois da escolha.
Depois David: "a resposta pode demorar um minuto do tempo real".
Agora: a resposta chega uns 50 a 60 segundos reais depois da escolha (e não espera mais o relógio do jogo).
Nos últimos 1,2 a 3,5 s (conforme o tamanho da resposta) a conversa mostra a bolha com três pontinhos
pulando, como o "escrevendo..." do WhatsApp. As outras mensagens não ficam presas nesse minuto.
Se o jogador fechar o computador, a resposta aparece quando ele voltar. O save só ganha o campo 'ate'
(hora real da entrega) na fila de respostas; um save antigo continua valendo.
"""
import hcmod

ENGINE_A = "state.queue.push({event:id,choice,at:workingTime(at+catalog.rules.replyDelayMinutes)});"
ENGINE_B = "state.queue.push({event:id,choice,at:workingTime(at),ate:Date.now()+50000+Math.floor(Math.random()*10000)});   /* [1.6.0] resposta ~1 min real depois */"

FILA_A = "if(q.at>at)continue;"
FILA_B = "if(q.at>at||(q.ate&&Date.now()<q.ate))continue;"

API_A = "getEvent:id=>byId.get(id),"
API_B = "getEvent:id=>byId.get(id),chegada:id=>state.queue.find(q=>q.event===id)?.ate,"

TICK_A = "function zapTick(){try{const now=zapNow();if(now===null)return;"
TICK_B = ("var zapDigitando=null;   /* [1.6.0] {contact, mostra, ate}: bolha \"escrevendo…\" nos últimos segundos */\n"
          "function zapTick(){try{if(zapDigitando&&Date.now()>zapDigitando.ate+1500)zapDigitando=null;const now=zapNow();if(now===null)return;")

CHG_A = "const changed=zapEngine.tick(now);if(changed){"
CHG_B = "const changed=zapEngine.tick(now);if(changed){if(zapDigitando&&Date.now()>=zapDigitando.ate)zapDigitando=null;"

SEND_A = "if(zapEngine.reply(b.dataset.zapSend,b.dataset.zapChoice,now)){zapVariant=0;render();zapScroll();}"
SEND_B = ("if(zapEngine.reply(b.dataset.zapSend,b.dataset.zapChoice,now)){zapVariant=0;"
          "try{const ev=zapEngine.getEvent(b.dataset.zapSend),op=ev&&ev.choices.find(x=>x.id===b.dataset.zapChoice);"
          "const ms=Math.max(1200,Math.min(3500,900+String(op?.response||'').length*20)),ate=zapEngine.chegada?.(b.dataset.zapSend)||Date.now()+55000;"
          "zapDigitando={contact:ev.contact,mostra:ate-ms,ate};"
          "setTimeout(()=>{if(current==='hookzap'&&zapSelected===ev.contact){render();zapScroll();}},Math.max(0,ate-ms-Date.now()));"
          "setTimeout(zapTick,Math.max(0,ate-Date.now())+60);}catch{}"
          "render();zapScroll();}")

LIST_A = ("${thread.messages.map(m=>`<div class=\"zap-line ${m.side}\"><div class=\"zap-bubble\"><p>${esc(playerText(m.text))}</p>"
          "<small>${zapStamp(m.at)}${m.side==='player'?' · '+esc(playerName()):''}</small></div></div>`).join('')}")
LIST_B = LIST_A + ("${zapDigitando&&zapDigitando.contact===c.id&&Date.now()>=zapDigitando.mostra?'<div class=\"zap-line npc\"><div class=\"zap-bubble zap-typing\" role=\"status\" "
                   "aria-label=\"'+esc(c.name)+' está escrevendo…\"><i></i><i></i><i></i></div></div>':''}")

CSS_A = ".zap-composer{margin-top:auto;"
CSS_B = (".zap-typing{display:inline-flex;gap:5px;align-items:center;padding:14px 16px!important}"
         ".zap-typing i{width:8px;height:8px;border-radius:50%;background:#8fa287;animation:zapPonto 1.2s infinite ease-in-out}"
         ".zap-typing i:nth-child(2){animation-delay:.15s}.zap-typing i:nth-child(3){animation-delay:.3s}"
         "@keyframes zapPonto{0%,60%,100%{transform:translateY(0);opacity:.45}30%{transform:translateY(-5px);opacity:1}}"
         + CSS_A)


def aplicar(h):
    h = hcmod.trocar(h, ENGINE_A, ENGINE_B, 'HookZap: resposta logo depois')
    h = hcmod.trocar(h, FILA_A, FILA_B, 'HookZap: espera o minuto real')
    h = hcmod.trocar(h, API_A, API_B, 'HookZap: hora da chegada')
    h = hcmod.trocar(h, TICK_A, TICK_B, 'HookZap: relógio espera o escrevendo')
    h = hcmod.trocar(h, CHG_A, CHG_B, 'HookZap: some a bolha quando chega')
    h = hcmod.trocar(h, SEND_A, SEND_B, 'HookZap: escrevendo ao escolher')
    h = hcmod.trocar(h, LIST_A, LIST_B, 'HookZap: bolha escrevendo')
    h = hcmod.trocar(h, CSS_A, CSS_B, 'HookZap: estilo dos pontinhos')
    return h
