"""1.4.2 · etapa 2 das anotações do David (13/12/2026): leitura e layout das tarefas.

(21, 31, 32) tela do código e da tabela pequena, fonte ruim de ler
(24) texto do pedido cinza e cortado em 3 linhas
"produtos (antes)": linhas da tabela em cinza-claro sobre creme (regra geral de tabela creme
   + texto claro do editor escuro) → tabelas do editor ficam escuras com texto claro, 15px
"Impressões não são documentos": SAÍDA espremida e "Usar 40 em" apagado
   → editor ocupa a tela (a página rola para a Entrega), saída com mais espaço que o código
"""
import hcmod

ANCORA = ".hcv-modo .hcv-ed,.hcv-modo .hcv-tab{flex:1 1 0;min-height:72px}"

CSS = """
/* [1.4.2 etapa 2] leitura e layout das tarefas */
section.hcv-modo{overflow-y:auto!important}
.hcv-modo .hcv{min-height:480px!important}
.hcv-modo .hcv-corpo,.hcv-form .hcv-corpo{flex:.8 1 0!important}
.hcv-modo .hcv-painel{flex:1.2 1 0!important;min-height:220px;max-height:none!important}
.hcv-modo .hcv-ed,.hcv-modo .hcv-tab{min-height:120px}
.hcv-form .hcv{height:max(600px,calc(100vh - 110px))!important;max-height:none!important}
.hcv-form .hcv-painel{flex:1.2 1 0!important;min-height:240px!important}
html body.workstation .hc-campaign-workspace .hcv table{background:#1e1e1e!important;color:#e8e8e8!important;font-size:15px!important}
html body.workstation .hc-campaign-workspace .hcv th{background:#2d2d2d!important;color:#9cdcfe!important;font-size:14px!important}
html body.workstation .hc-campaign-workspace .hcv td{color:#e8e8e8!important;font-size:15px!important}
html body.workstation .hcv .hc-escolha,html body.workstation .hcv .hc-escolha>span{color:#3b3320!important;font-weight:600}
html body.workstation .hc-campaign-workspace .hcv-faixa{max-height:none!important;overflow:visible!important;color:#2b3046!important}
"""


ZOOM_ANTES = "im.onclick=()=>f.classList.toggle('grande');"
# a figura fica dentro da caixa de fala; o "position:fixed" dela ficava preso à caixa e saía cortado.
# agora a imagem grande abre numa camada própria no <body>, centralizada, inteira, com botão Fechar.
ZOOM_DEPOIS = ("im.onclick=e=>{e.stopPropagation();hcZoomImagem(src);};")
ZOOM_FUNC = r"""function hcZoomImagem(src){/* [1.4.2 etapa 2] imagem ampliada da fala por cima de tudo */
 document.querySelector('.hc-zoom-fala')?.remove();
 const z=document.createElement('div');z.className='hc-zoom-fala';z.setAttribute('role','dialog');z.setAttribute('aria-label','Imagem ampliada');
 const b=document.createElement('button');b.type='button';b.textContent='\u2715 Fechar';
 const im=document.createElement('img');im.src=src;im.alt='';
 const fechar=()=>{z.remove();document.removeEventListener('keydown',tecla,true);};
 const tecla=e=>{if(e.key==='Escape'){e.stopPropagation();e.preventDefault();fechar();}};
 z.onclick=e=>{e.stopPropagation();fechar();};b.onclick=e=>{e.stopPropagation();fechar();};
 document.addEventListener('keydown',tecla,true);
 z.append(b,im);document.body.append(z);b.focus();
 if(!document.getElementById('hc-zoom-fala-css')){const s=document.createElement('style');s.id='hc-zoom-fala-css';
  s.textContent='.hc-zoom-fala{position:fixed;inset:0;z-index:2147483000;background:#000d;display:grid;place-items:center;padding:56px 4vw 4vh;cursor:zoom-out}'
  +'.hc-zoom-fala img{max-width:92vw;max-height:calc(100vh - 90px);object-fit:contain;border-radius:8px;box-shadow:0 8px 40px #000a}'
  +'.hc-zoom-fala button{position:fixed;top:14px;right:18px;font:600 15px Lexend,"Segoe UI",sans-serif;padding:8px 16px;border-radius:9px;border:0;background:#fff;color:#1d2a33;cursor:pointer;box-shadow:0 3px #0005}';
  document.head.append(s);}
}
"""
FUNC_ANCORA = "function hcImagemFala(l){"


# (26) "erro na cronologia do HookZap da Renata": o arco da chuva ("O crachá das 6h12") é um dia só,
# mas cada mensagem seguinte só podia chegar NO DIA SEGUINTE ao fechamento da anterior (e no máximo 3
# por dia). A Renata perguntava "Tá todo mundo bem?" um dia depois da chuva e o dia da chuva durava ~10 dias.
# Agora a continuação da chuva chega no mesmo dia, 12 min depois da resposta, mesmo passando do limite do dia.
# E o arco só começa depois da cena H07 (a chuva-06 fala do insumo, que a cronologia segura até a H07;
# antes, a conversa parava no meio esperando a cena).
ZAP1_A = "if(at%1440>=490&&at%1440<=1040&&at>=state.nextAt&&count<catalog.rules.dailyLimit&&pending<catalog.rules.maxPending){"
ZAP1_B = ("const hcSoChuva=!(at>=state.nextAt&&count<catalog.rules.dailyLimit)&&eligible().some(e=>e.arc==='chuva'&&e.prerequisite&&day(state.records[e.prerequisite].closedAt)===day(at)&&at-state.records[e.prerequisite].closedAt>=12);   /* [1.4.2] a chuva acontece num dia so */\n"
          "    if(at%1440>=490&&at%1440<=1040&&(hcSoChuva||at>=state.nextAt&&count<catalog.rules.dailyLimit)&&pending<catalog.rules.maxPending){")
ZAP2_A = "const candidates=eligible().filter(e=>!busyContacts.has(e.contact)&&(!e.prerequisite||day(state.records[e.prerequisite].closedAt)<day(at)));"
ZAP2_B = "const candidates=eligible().filter(e=>!busyContacts.has(e.contact)&&(!e.prerequisite||e.arc==='chuva'||day(state.records[e.prerequisite].closedAt)<day(at))).filter(e=>!hcSoChuva||e.arc==='chuva');"
ZAP3_A = "const pool=progressing.length&&random()<.65?progressing:candidates;"
ZAP3_B = "const hcChuvaSeg=candidates.filter(e=>e.arc==='chuva'&&e.prerequisite);const pool=hcChuvaSeg.length?hcChuvaSeg:progressing.length&&random()<.65?progressing:candidates;"
CRONO_A = '{"termo":"insumo","cena":"H07","nota":"caixas de insumo no corredor"},'
CRONO_B = '{"termo":"\\"arc\\":\\"chuva\\"","cena":"H07","nota":"arco da chuva s\\u00f3 depois da H07 (1.4.2)"},' + CRONO_A


def aplicar(h):
    h = hcmod.trocar(h, ZAP1_A, ZAP1_B, '1.4.2 etapa 2 chuva no mesmo dia (portão)')
    h = hcmod.trocar(h, ZAP2_A, ZAP2_B, '1.4.2 etapa 2 chuva no mesmo dia (candidatos)')
    h = hcmod.trocar(h, ZAP3_A, ZAP3_B, '1.4.2 etapa 2 chuva no mesmo dia (escolha)')
    h = hcmod.trocar(h, CRONO_A, CRONO_B, '1.4.2 etapa 2 chuva depois da H07')
    h = hcmod.trocar(h, ANCORA, ANCORA + CSS, '1.4.2 etapa 2 layout das tarefas')
    h = hcmod.trocar(h, ZOOM_ANTES, ZOOM_DEPOIS, '1.4.2 etapa 2 imagem ampliada')
    h = hcmod.trocar(h, FUNC_ANCORA, ZOOM_FUNC + FUNC_ANCORA, '1.4.2 etapa 2 função da imagem ampliada')
    return h
