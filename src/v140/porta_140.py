"""1.4.0 · gesto de abrir porta (03/12/2026, pedido do David).
uso como módulo: h = porta_140.aplicar(h)
- Quando o NPC para diante de uma porta fechada (a porta abre depois de 1,5 s com alguém perto), em vez de ficar
  parado ele estica o braço (clipe 'reach', o mesmo de pegar na máquina de lanches). Sem animação nova: não pesa na memória.
- O gesto começa 0,1 s depois de encostar na folha (ao encostar o NPC anda aos trancos; assim o braço não pisca) e dura
  pelo menos 0,9 s, mesmo que a porta termine de abrir antes: parece que ele empurra a porta. Se ela demorar, o braço
  continua até abrir. Depois de um gesto, só repete 3 s mais tarde (não fica repetindo na mesma porta).
- Vale para quem anda pelo caminhante do jogo: rotinas (vida) e o teste de rota do editor. A diarista com o carrinho
  continua parada (as mãos estão no carrinho). Marcos e Sérgio têm movimento próprio e não mudam."""

GESTO_MIN = .9      # s: duração mínima do braço esticado
GESTO_INICIO = .1   # s parado na folha antes de começar


def _troca(h, a, b, onde):
    assert h.count(a) == 1, 'porta_140: %s (%d)' % (onde, h.count(a))
    return h.replace(a, b)


def aplicar(h):
    h = _troca(h, "function walkerStep(w,dt){\n w.clock+=dt;\n",
               "function walkerStep(w,dt){\n w.clock+=dt;\n"
               " if(w.gestoAte&&w.clock<w.gestoAte){w.speed=0;return {clip:'reach',time:w.clock-w.gestoIni,arrived:false};}   /* [1.4.0] braço na porta: tempo mínimo */\n",
               'segura')
    h = _troca(h, "{w.anchor.x=next.x;w.anchor.z=next.z;w.stuck=0;w.travado=0;}",
               "{w.anchor.x=next.x;w.anchor.z=next.z;w.stuck=0;w.travado=0;w.naPorta=0;}", 'andou')
    h = _troca(h, "else{w.speed=0;w.stuck+=dt;w.travado=(w.travado||0)+dt;",
               "else{w.speed=0;w.stuck+=dt;w.travado=(w.travado||0)+dt;"
               "w.naPorta=portaFechadaNo(next.x,next.z)?(w.naPorta||0)+dt:0;"
               "if(w.naPorta>=%s&&!(w.clock-(w.gestoIni??-1e9)<3)){w.gestoIni=w.clock;w.gestoAte=w.clock+%s;}   /* [1.4.0] parado na porta fechada: estica o braço */"
               % (GESTO_INICIO, GESTO_MIN), 'parou')
    h = _troca(h, "return {clip:w.speed>.05?'walk':'idle',arrived:false};\n}",
               "if(w.naPorta>=%s&&w.speed<=.05&&w.gestoIni!=null)return {clip:'reach',time:w.clock-w.gestoIni,arrived:false};   /* [1.4.0] porta ainda fechada: continua com o braço */\n"
               " return {clip:w.speed>.05?'walk':'idle',arrived:false};\n}" % GESTO_INICIO, 'clipe')
    h = _troca(h, "const passo=walkerStep(w,dt);v.anchor={x:w.anchor.x,z:w.anchor.z,angle:w.anchor.angle};pose(passo.clip);",
               "const passo=walkerStep(w,dt);v.anchor={x:w.anchor.x,z:w.anchor.z,angle:w.anchor.angle};"
               "pose(passo.clip,passo.time!=null?{time:passo.time}:{});", 'rotina')
    return h
