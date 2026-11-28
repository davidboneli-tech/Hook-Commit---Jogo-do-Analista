"""1.4.0 · parte 2: promoção como acontecimento (chamado da Renata, conversa com números e 4 respostas,
palmas, roupa nova e o jogador girando no carrossel).
uso: python patch_promo.py entrada.html saida.html   (promo.js fica na mesma pasta; usa a trama_lib da 1.3.0)
Aplicar numa build 1.3.1 (com ou sem o tour)."""
import sys, os
aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(aqui, '..', 'trama_130'))
from trama_lib import Build, troca
src, dst = sys.argv[1:3]
b = Build(src)
t = b.campanha()
assert '[1.4.0] PROMOÇÃO' not in t, 'essa build já tem a promoção nova'

# conclusão do projeto final: pleno e sênior viram chamado da Renata (o projeto do sênior, sem promoção, continua igual)
A = "setTimeout(()=>speak(proj.final.map(l=>({...l})),{title:titulo,semAdiar:true,onfinish:()=>{"
t = troca(t, A, "if(nivel!=='nenhuma'){hcPromoChamar(proj);return;}" + A, onde='concluirProjeto')
# painel lateral do escritório: botão da Renata
A = "const c=availableScene();if(c){const id=c.falas[0]?.personagem||'helena',b=button('',()=>sceneCard(c));"
t = troca(t, A, "if(state.flags?.promo){const b=button('',()=>hcPromoIr());b.append(face('renata'),el('span','!','hc-campaign-badge'));b.title='Passar na sala da Renata';rail.append(b);}" + A, onde='rail')
# computador: "O que fazer agora" e o botão
A = " const r=rank(),pre="
t = troca(t, A, " if(state.flags?.promo&&state.onboarding==='ready')agora={tipo:'promo',titulo:'Passar na sala da Renata',...pessoa('renata'),rotulo:'Recado de Renata Campos · RH',texto:'Pode passar na minha sala antes de ir embora? Coisa rápida.',botao:'Ir até a Renata',tags:[['Importante','a']]};\n" + A, onde='painel')
A = " if(a.tipo==='tarefa'){selectedMission=a.id;return 'tasks';}"
t = troca(t, A, " if(a.tipo==='promo'){fecharComputador();setTimeout(hcPromoIr,300);return null;}\n" + A, onde='painelAcao')
# carrossel: no quadro "Roupa nova" o fundo abre e o jogador 3D gira de perto
A = "caixa.replaceChildren(b);const p=hcBt('Pular ⏭'"
t = troca(t, A, "caixa.replaceChildren(b);{const roupa=/Roupa nova/.test(quadros[i]);caixa.style.background=roupa?'linear-gradient(transparent 45%,#0d0c10d9)':'#0d0c10e6';if(roupa){b.querySelector('img')?.remove();b.style.transform='translateY(20vh)';hcGiraJogador(3000);}}const p=hcBt('Pular ⏭'", onde='carrossel')
t = troca(t, "Uma mesa perto da janela, com espaço para dois monitores e um caderno.", "Uma mesa em L, com mais espaço para espalhar os papéis e pensar.", onde='mesa pleno')
# ganchos de teste
t = troca(t, "root.__camp={", "root.__camp={promoChamar:id=>hcPromoChamar(missionById.get(id)),promoIr:()=>hcPromoIr(),promoConversa:id=>hcPromoConversa(missionById.get(id)),", onde='__camp')
t += '\n' + open(os.path.join(aqui, 'promo.js'), encoding='utf-8').read()
b.gravar_campanha(t)

# escritório: câmera de perto no jogador e giro
A = "locate:name=>{const n=officeNpc(name);"
assert b.h.count(A) == 1, b.h.count(A)
b.h = b.h.replace(A, "focoJogador:()=>{setZoom('close');officeFocus={x:pos.x,y:(pos.y||0)+.7,z:pos.z,time:8};focusCamera(officeFocus.x,officeFocus.y,officeFocus.z);return true;},girar:a=>{angle=a;},  /* [1.4.0] promoção */\n  " + A)
b.salvar(dst)
print('ok', len(b.h))
