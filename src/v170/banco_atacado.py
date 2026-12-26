"""Banco hookcommit no ramo certo (item 9 de teste_1.5.0_david.md; OK do David em 20/12/2026: "Troca os produtos e os clientes").

A Hook & Commit é um atacado para mercados. O banco do Console SQL e do Painel BI tinha informática, papelaria e
embalagem, e clientes como Academia, Oficina e Ótica. Agora:
- categorias: Alimentos, Bebidas, Laticínios, Limpeza, Higiene (as mesmas palavras das tarefas);
- 35 produtos de mercado vendidos por unidade, fardo c/6 ou caixa c/12 (preço acompanha o tamanho);
- clientes: Mercado, Mercearia, Supermercado, Minimercado, Padaria, Empório, Hortifrúti, Açougue, Lanchonete, Restaurante;
  segmento: Supermercado, Mercado de bairro, Padaria ou Food service.
Cidades de Santa Catarina inteira (David, 26/12/2026: "pode usar de toda SC"). Mesma semente, mesmo tamanho (58 clientes, 96 produtos, 312 vendas, agosto a outubro de 2026).
Nenhuma tarefa confere número contra este banco (cada tarefa traz as próprias tabelas): só o Console SQL livre e o Painel BI mudam.
Save no mesmo formato.

uso na montagem:  import banco_atacado; h = banco_atacado.aplicar(h)
O bloco antigo é lido de computador_120/apps_pc.js (é igual ao que está na build).
"""
import os
import hcmod

AQUI = os.path.dirname(os.path.abspath(__file__))
APPS = os.path.join(AQUI, '..', 'computador_120', 'apps_pc.js')

NOVO = r""" const BANCO=(()=>{const r=rng(20261015),pega=a=>a[Math.floor(r()*a.length)];   /* [banco do atacado] produtos e clientes de mercado */
  const cidades=['Joinville','Joinville','Florianópolis','Florianópolis','Blumenau','Blumenau','Chapecó','Chapecó','Criciúma','Itajaí','Tubarão','Lages','Joaçaba','São Bento do Sul','Rio do Sul','Laguna'];   /* [1.7.0] Santa Catarina inteira (David, 26/12); repetida = mais clientes */
  const tipos=['Mercado','Mercado','Mercearia','Mercearia','Supermercado','Minimercado','Padaria','Padaria','Empório','Hortifrúti','Açougue','Lanchonete','Restaurante'];
  const nomes=['Sol','União','Central','Bom Preço','Estrela','Vitória','Primavera','São Jorge','Aurora','Boa Vista','do Bairro','Nova Era','Ipê','Jardim','Real','Esperança','Santa Clara','Rio Branco','Paraíso','Liberdade'];
  const seg=t=>t==='Supermercado'?'Supermercado':t==='Padaria'?'Padaria':t==='Lanchonete'||t==='Restaurante'?'Food service':'Mercado de bairro';
  const clientes=[],usados=new Set();
  for(let i=1;clientes.length<58;i++){const tipo=pega(tipos),nome=tipo+' '+pega(nomes);if(usados.has(nome))continue;usados.add(nome);
   const cidade=pega(cidades),mes=1+Math.floor(r()*9),dia=1+Math.floor(r()*27);clientes.push([clientes.length+1,nome,cidade,seg(tipo),`2026-${String(mes).padStart(2,'0')}-${String(dia).padStart(2,'0')}`]);}
  const cats=[['Alimentos',[['Arroz tipo 1 5 kg',27.9],['Feijão carioca 1 kg',8.5],['Óleo de soja 900 ml',7.2],['Açúcar refinado 5 kg',22.9],['Café 500 g',17.9],['Macarrão espaguete 500 g',4.6],['Farinha de trigo 1 kg',5.4],['Sal refinado 1 kg',2.9],['Molho de tomate 340 g',3.2],['Biscoito recheado 130 g',2.8]]],
   ['Bebidas',[['Refrigerante 2 L',8.9],['Água mineral 1,5 L',2.4],['Suco de caixinha 1 L',6.5],['Achocolatado 400 g',8.9],['Chá mate 1 L',5.5],['Água de coco 1 L',7.9]]],
   ['Laticínios',[['Leite integral 1 L',4.9],['Leite em pó 400 g',19.9],['Manteiga 200 g',11.5],['Queijo muçarela 1 kg',39.9],['Iogurte 170 g',2.9],['Requeijão 200 g',8.4]]],
   ['Limpeza',[['Detergente 500 ml',2.4],['Sabão em pó 1 kg',12.9],['Desinfetante 2 L',9.9],['Água sanitária 2 L',6.5],['Amaciante 2 L',14.9],['Esponja c/3',4.5],['Saco de lixo 50 L c/10',7.9]]],
   ['Higiene',[['Papel higiênico 12 rolos',18.75],['Sabonete 85 g',2.3],['Creme dental 90 g',4.2],['Xampu 350 ml',15.9],['Desodorante 150 ml',12.9],['Fralda pacote',49.9]]]];
  const tam=[['',1],['',1],[' · fardo c/6',6*.95],[' · caixa c/12',12*.92]];   /* unidade sai mais; fardo e caixa com desconto de atacado */
  const produtos=[];
  while(produtos.length<96){const [c,its]=pega(cats),[it,p]=pega(its),[v,f]=pega(tam);const nome=it+v;
   if(produtos.some(x=>x[1]===nome))continue;produtos.push([produtos.length+1,nome,c,Math.round(p*f*(.94+r()*.12)*100)/100]);}
  const vendas=[];
  for(let i=1;i<=312;i++){const cl=pega(clientes),pr=pega(produtos),q=1+Math.floor(r()*(/fardo|caixa/.test(pr[1])?12:40));
   const d=new Date(Date.UTC(2026,7,1)+Math.floor(r()*75)*86400000);const data=d.toISOString().slice(0,10);
   vendas.push([i,data,cl[0],cl[2],pr[0],q,Math.round(q*pr[3]*100)/100]);}
  return {
   vendas:{colunas:['id','data','cliente_id','cidade','produto_id','quantidade','valor'],linhas:vendas},
   clientes:{colunas:['id','nome','cidade','segmento','desde'],linhas:clientes},
   produtos:{colunas:['id','nome','categoria','preco'],linhas:produtos}};
 })();"""


def bloco_antigo():
    s = open(APPS, encoding='utf-8').read()
    a = s.index(' const BANCO=(()=>{')
    b = s.index(' })();', a) + 6
    return s[a:b]


def aplicar(h):
    h = hcmod.trocar(h, bloco_antigo(), NOVO, 'banco hookcommit do atacado')
    return hcmod.trocar(h, '"e só em Campinas?"', '"e só em Joinville?"', 'visita guiada do Painel BI')
