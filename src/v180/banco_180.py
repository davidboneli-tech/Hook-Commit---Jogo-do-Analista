"""1.8.0 · etapa 1 do banco da empresa (David, 01/01/2027; itens 69 e 71 de teste_1.7.1_david.md).
- Banco novo: 5.000 vendas, 300 clientes e 96 produtos, com os erros de cadastro que o David pediu (banco.js).
- Console SQL e Editor Python leem o banco "como chegou"; o Painel BI mostra os mesmos dados já arrumados.
- Abertura em texto, contada pelo Marcos (origem.js).
Nenhuma tarefa confere número contra este banco. O save não muda de formato."""
import os
import hcmod
from hcmod import trocar

AQUI = os.path.dirname(os.path.abspath(__file__))
le = lambda n: open(os.path.join(AQUI, n), encoding='utf-8').read()


def um(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90])
    return t.replace(a, b)


def entre(t, a, b, novo):
    """troca do começo de a até antes de b"""
    assert t.count(a) == 1, (t.count(a), a[:90])
    i = t.index(a); j = t.index(b, i)
    return t[:i] + novo + t[j:]


def estacao(t):
    # ---- banco ----
    t = entre(t, " const BANCO=(()=>{const r=rng(20261015)", " const csv=t=>", le('banco.js'))
    t = um(t, "const csv=t=>t.colunas.join(',')+'\\n'+t.linhas.map(l=>l.map(v=>typeof v", "const csv=t=>t.colunas.join(',')+'\\n'+t.linhas.map(l=>l.map(v=>v==null?'':typeof v")
    t = um(t, " function tabelasBanco(){const out={};for(const [n,t] of Object.entries(BANCO))out[n]=csv(t);",
           " const CSVS={};function tabelasBanco(){const out={};for(const [n,t] of Object.entries(BANCO))out[n]=CSVS[n]||=csv(t);")
    t = um(t, "window.HC_BANCO=BANCO;", "window.HC_BANCO=LIMPO;window.HC_BANCO_BRUTO=BANCO;window.hcTabelasBanco=tabelasBanco;window.hcColunasBanco=colunasDe;")
    # ---- Console SQL ----
    t = um(t, " /* ---------- Console SQL ---------- */\n", le('origem.js') + " /* ---------- Console SQL ---------- */\n")
    t = um(t, '<ul class="hcs-arv">${arvore}</ul>', '<ul class="hcs-arv">${arvore}</ul><button type="button" class="hcor-bt" data-banco-origem>📖 De onde vieram estes dados?</button>')
    t = um(t, "const EXEMPLOS=[{nome:'total_por_cidade.sql',sql:\"SELECT cidade,", "const EXEMPLOS=[{nome:'total_por_cidade.sql',sql:\"-- Repare: a mesma cidade aparece escrita de vários jeitos\\nSELECT cidade,")
    t = um(t, "dica=dicaErro(e?.message||'', 'sql',{tabela:tb,colunas:colunasDe(tb).length?colunasDe(tb):colunasDe('vendas')});",
           "dica=/no such table/.test(e?.message||'')?'As tabelas do banco são: vendas, clientes, produtos e projetos.':dicaErro(e?.message||'', 'sql',{tabela:tb,colunas:colunasDe(tb).length?colunasDe(tb):colunasDe('vendas')});")
    # LOWER/UPPER com acento, só no banco da empresa (o SQLite puro não muda Ó para ó)
    t = um(t, "    _con = sqlite3.connect(':memory:')\n", "    _con = sqlite3.connect(':memory:')\n"
           "    if 'vendas' in _tabelas and 'projetos' in _tabelas:\n"
           "        _con.create_function('lower', 1, lambda s: s.lower() if isinstance(s, str) else s)\n"
           "        _con.create_function('upper', 1, lambda s: s.upper() if isinstance(s, str) else s)\n")
    # ---- Editor Python (tela livre) ----
    t = entre(t, "const defaults={python:", ",notes:", "const defaults={python:'# Banco da empresa: vendas, clientes, produtos e projetos (o pandas já vem como pd)\\n"
              "# Os dados estão como chegaram. Repare nos nomes, telefones e datas antes de calcular.\\n\\nclientes.head(20)\\n',"
              "sql:'-- Banco da empresa: vendas, clientes, produtos e projetos\\n\\nSELECT *\\nFROM vendas\\nLIMIT 20;\\n'")
    t = um(t, "executarLivre(language,ed.value,{projetos:projetosCsv()})", "executarLivre(language,ed.value,window.hcTabelasBanco?.()||{projetos:projetosCsv()})")
    t = um(t, "(dicaErro(e.message,language)?'<p>💡 '+esc(dicaErro(e.message,language))+'</p>':'')", "((d=>d?'<p>💡 '+esc(d)+'</p>':'')(dicaLivre(e.message,ed.value)))")
    t = um(t, "async function executarRascunho(){", """// [1.8.0] dica com as tabelas do banco da empresa
function dicaLivre(msg,codigo){const T=['vendas','clientes','produtos','projetos'];
 if(/no such table|NameError: name/.test(msg))return 'As tabelas são: vendas, clientes, produtos e projetos.'+(language==='python'?' O pandas está em pd.':'');
 if(/no such column|KeyError/.test(msg))return 'Essa coluna não existe. '+T.filter(n=>new RegExp('\\\\b'+n+'\\\\b').test(codigo)).map(n=>n+': '+(window.hcColunasBanco?.(n)||[]).join(', ')).join(' · ');
 return dicaErro(msg,language);}
async function executarRascunho(){""")
    t = um(t, "Tabela disponível: projetos. Ex.: SELECT status, COUNT(*) FROM projetos GROUP BY status;", "Tabelas: vendas, clientes, produtos e projetos.")
    t = um(t, "Tabela disponível: projetos (DataFrame). pandas já vem como pd.", "Tabelas: vendas, clientes, produtos e projetos. O pandas é pd.")
    t = um(t, "<b>Primeiro dia: conhecer os dados</b><br>1 linha = 1 projeto. Confira as colunas antes de calcular.</p>",
           "<b>Banco da empresa: os dados estão como chegaram</b><br>Tem nome, telefone e data fora do padrão. Observe antes de calcular.</p><button type=\"button\" class=\"hcor-bt\" data-banco-origem>📖 De onde vieram estes dados?</button>")
    i = t.index('<section class="panel"><div class="workhead"><span>projetos_empresa.csv</span>'); j = t.index('</section>', i)
    assert 'data-file="dictionary"' in t[i:j]
    t = t[:i] + """<section class="panel"><div class="workhead"><span>Tabelas do banco</span><span class="tag" id="rowCount"></span></div><div class="data-tools"><label class="sr" for="dataSearch">Procurar na tabela</label><input id="dataSearch" placeholder="Procurar na tabela…"><label class="sr" for="statusFilter">Tabela</label><select id="statusFilter">${['clientes','vendas','produtos','projetos'].map(n=>`<option>${n}</option>`).join('')}</select></div><div class="tablewrap" id="dataTable">${tabelaBanco('clientes','').html}</div>""" + t[j:]
    t = entre(t, "function filterData(){", "function dialog(title,body)", """// [1.8.0] painel com as tabelas do banco da empresa: procura em tudo e mostra até 50 linhas
function tabelaBanco(nome,q){const b=window.HC_BANCO_BRUTO?.[nome]||{colunas:['projeto','cliente','responsavel','prazo','status','valor'],linhas:data};
 const L=b.linhas.filter(l=>!q||l.join(' ').toLocaleLowerCase('pt-BR').includes(q)),n=L.length.toLocaleString('pt-BR')+(L.length===1?' linha':' linhas');
 return {n:n+(L.length>50?' · mostrando 50':''),html:L.length?`<table class="dataset"><thead><tr>${b.colunas.map(c=>`<th>${c}</th>`).join('')}</tr></thead><tbody>${L.slice(0,50).map(l=>`<tr>${l.map(v=>`<td>${v==null?'':esc(String(v))}</td>`).join('')}</tr>`).join('')}</tbody></table>`:'<div class="empty">Nada encontrado nessa tabela.</div>'};}
function filterData(){const r=tabelaBanco(document.getElementById('statusFilter').value,document.getElementById('dataSearch').value.trim().toLocaleLowerCase('pt-BR'));document.getElementById('dataTable').innerHTML=r.html;document.getElementById('rowCount').textContent=r.n;}
""")
    # ---- Painel BI ----
    t = um(t, "const MESES={'08':'Agosto','09':'Setembro','10':'Outubro'};", "const MESES={'01':'Janeiro','02':'Fevereiro','03':'Março','04':'Abril','05':'Maio','06':'Junho','07':'Julho','08':'Agosto','09':'Setembro','10':'Outubro'};")
    t = um(t, "opcoes('mes',Object.entries(MESES),'Mês')", "opcoes('mes',Object.entries(MESES).sort((a,b)=>a[0].localeCompare(b[0])),'Mês')")
    t = um(t, "text-anchor=\"middle\" class=\"hcb-v\">${reais(v)}</text><text x=\"${x+bw*.3}\" y=\"${H+30}\" text-anchor=\"middle\" class=\"hcb-l\">${MESES[m]||m}</text>",
           "text-anchor=\"middle\" class=\"hcb-v\">${Math.round(v/1000)} mil</text><text x=\"${x+bw*.3}\" y=\"${H+30}\" text-anchor=\"middle\" class=\"hcb-l\">${(MESES[m]||m).slice(0,3)}</text>")
    t = um(t, "Banco hookcommit · agosto a outubro de 2026 · os mesmos dados do Console SQL", "Banco da empresa · janeiro a outubro de 2026 · os mesmos dados do SQL e do Python, já arrumados")
    return t


CSS = """.hcor-bt{display:inline-block;margin:8px 0;padding:7px 11px;border:1px solid #c9d6e2;border-radius:9px;background:#fffdf7;color:#2a4059;font:600 13px/1.3 inherit;font-family:inherit;cursor:pointer;text-align:left}.hcor-bt:hover{background:#fdf3da}.hcor{font-size:16px;line-height:1.55;max-width:62ch}.hcor p{margin:0 0 11px}.hcor h3{margin:16px 0 6px;font-size:17px}.hcor ul{margin:0 0 11px;padding-left:20px}.hcor-topo{display:flex;align-items:center;gap:12px;margin-bottom:12px}.hcor-topo img{width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:top;background:#eee4d2}.hcor-topo small{display:block;opacity:.75}.hcor details{margin:12px 0;padding:10px 13px;border-radius:10px;background:#fdf3da;color:#2a4059}.hcor summary{cursor:pointer;font-weight:700}.hcor details p{margin:8px 0 0}"""


def aplicar(h):
    # o banco, a tela do Python e o painel ficam em scripts da mesma página do computador
    h = hcmod.editar(h, " const BANCO=(()=>{const r=rng(20261015)", lambda t: um(estacao(t), " const ORIGEM_K=", " {const e=document.createElement('style');e.textContent=`" + CSS + "`;document.head.append(e);}\n const ORIGEM_K="), 'banco da empresa')
    return h
