 /* [1.8.0] Banco da empresa com 5 mil vendas (David, 01/01/2027).
    LIMPO: os dados certos, usados pelo Painel BI. BANCO: os mesmos dados "como chegaram", usados no Console SQL e no Editor Python.
    Tudo que foi estragado tem conserto com o que está nas tabelas; consertado, o total bate com o do painel. */
 const [LIMPO,BANCO]=(()=>{const r=rng(20261015),pega=a=>a[Math.floor(r()*a.length)],doisD=n=>String(n).padStart(2,'0');
  const cidades=['Joinville','Joinville','Florianópolis','Florianópolis','Blumenau','Blumenau','Chapecó','Chapecó','Criciúma','Itajaí','Tubarão','Lages','Joaçaba','São Bento do Sul','Rio do Sul','Laguna'];   /* repetida = mais clientes */
  const DDD={'Florianópolis':48,'Criciúma':48,'Tubarão':48,'Laguna':48,'Chapecó':49,'Lages':49,'Joaçaba':49};
  const tipos=['Mercado','Mercado','Mercearia','Mercearia','Supermercado','Minimercado','Padaria','Padaria','Empório','Hortifrúti','Açougue','Lanchonete','Restaurante'];
  const nomes=['Sol','União','Central','Bom Preço','Estrela','Vitória','Primavera','São Jorge','Aurora','Boa Vista','do Bairro','Nova Era','Ipê','Jardim','Real','Esperança','Santa Clara','Rio Branco','Paraíso','Liberdade','Bela Vista','Santo Antônio','São José','Progresso','Avenida','da Praça','Bom Jesus','Pinheiros','Serra Azul','Mar Azul','Colonial','Família','Amizade','Pérola','Planalto','São Francisco','Girassol','Horizonte Azul','Modelo','Alvorada'];
  const seg=t=>t==='Supermercado'?'Supermercado':t==='Padaria'?'Padaria':t==='Lanchonete'||t==='Restaurante'?'Food service':'Mercado de bairro';
  const semAcento=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  const clientes=[],usados=new Set();
  while(clientes.length<300){const tipo=pega(tipos),nome=tipo+' '+pega(nomes);if(usados.has(nome))continue;usados.add(nome);
   const cidade=pega(cidades),ano=r()<.12?2026:2017+Math.floor(r()*9),mes=1+Math.floor(r()*(ano===2026?8:12)),dia=1+Math.floor(r()*28);
   const tel=`(${DDD[cidade]||47}) 90${doisD(Math.floor(r()*100))}${Math.floor(r()*10)}-${String(Math.floor(r()*10000)).padStart(4,'0')}`;   /* 90xxx não existe: não liga para ninguém */
   clientes.push([clientes.length+1,nome,tel,semAcento(nome).toLowerCase().replace(/ /g,'')+'@exemplo.com',cidade,seg(tipo),`${ano}-${doisD(mes)}-${doisD(dia)}`]);}
  const cats=[['Alimentos',[['Arroz tipo 1 5 kg',27.9],['Feijão carioca 1 kg',8.5],['Óleo de soja 900 ml',7.2],['Açúcar refinado 5 kg',22.9],['Café 500 g',17.9],['Macarrão espaguete 500 g',4.6],['Farinha de trigo 1 kg',5.4],['Sal refinado 1 kg',2.9],['Molho de tomate 340 g',3.2],['Biscoito recheado 130 g',2.8]]],
   ['Bebidas',[['Refrigerante 2 L',8.9],['Água mineral 1,5 L',2.4],['Suco de caixinha 1 L',6.5],['Achocolatado 400 g',8.9],['Chá mate 1 L',5.5],['Água de coco 1 L',7.9]]],
   ['Laticínios',[['Leite integral 1 L',4.9],['Leite em pó 400 g',19.9],['Manteiga 200 g',11.5],['Queijo muçarela 1 kg',39.9],['Iogurte 170 g',2.9],['Requeijão 200 g',8.4]]],
   ['Limpeza',[['Detergente 500 ml',2.4],['Sabão em pó 1 kg',12.9],['Desinfetante 2 L',9.9],['Água sanitária 2 L',6.5],['Amaciante 2 L',14.9],['Esponja c/3',4.5],['Saco de lixo 50 L c/10',7.9]]],
   ['Higiene',[['Papel higiênico 12 rolos',18.75],['Sabonete 85 g',2.3],['Creme dental 90 g',4.2],['Xampu 350 ml',15.9],['Desodorante 150 ml',12.9],['Fralda pacote',49.9]]]];
  const tam=[['',1],['',1],[' · fardo c/6',6*.95],[' · caixa c/12',12*.92]];   /* unidade sai mais; fardo e caixa com desconto de atacado */
  const produtos=[];
  while(produtos.length<96){const [c,its]=pega(cats),[it,p]=pega(its),[v,f]=pega(tam);const nome=it+v;
   if(produtos.some(x=>x[1]===nome))continue;produtos.push([produtos.length+1,nome,c,Math.round(p*f*(.94+r()*.12)*100)/100]);}
  /* 4.960 vendas em dias úteis, de janeiro a 14 de outubro de 2026 */
  const PESO=[.74,.76,.86,.82,.92,.88,.9,1,.94,.98],datas=[],ini=Date.UTC(2026,0,2);
  while(datas.length<4960){const d=new Date(ini+Math.floor(r()*286)*864e5);if(d.getUTCDay()%6===0||r()>PESO[d.getUTCMonth()])continue;datas.push(d.toISOString().slice(0,10));}
  datas.sort();
  const vendas=datas.map((data,i)=>{let cl;do cl=pega(clientes);while(cl[6]>data);const pr=produtos[Math.floor(r()*r()*produtos.length)],q=1+Math.floor(r()*(/fardo|caixa/.test(pr[1])?12:40));
   return [i+1,data,cl[0],cl[4],pr[0],q,Math.round(q*pr[3]*100)/100];});

  /* ---- a partir daqui, os erros de cadastro ---- */
  const alterna=s=>[...s].map((c,i)=>i%2?c.toUpperCase():c.toLowerCase()).join('');
  const caixa=s=>pega([x=>x.toUpperCase(),x=>x.toLowerCase(),alterna,x=>' '+x,x=>x+'  '])(s);
  const dataRuim=s=>{const [a,m,d]=s.split('-');return pega([`${d}/${m}/${a}`,`${d}/${m}/${a}`,`${a}/${m}/${d}`,`${d}-${m}-${a}`]);};
  const foneRuim=s=>{const n=s.replace(/\D/g,'');return pega([n,n.slice(2),'+55 '+n,n.slice(0,2)+' '+n.slice(2),n.slice(0,2)+'.'+n.slice(2,7)+'.'+n.slice(7),'0'+n.slice(0,2)+'-'+n.slice(2)]);};
  const cRuim=clientes.map(c=>{const [id,nome,tel,mail,cid,sg,desde]=c;return [id,r()<.24?caixa(nome):nome,r()<.06?null:r()<.4?foneRuim(tel):tel,r()<.08?null:r()<.08?mail.toUpperCase():mail,
   r()<.04?null:r()<.14?caixa(cid):cid,r()<.06?null:r()<.08?sg.toUpperCase():sg,r()<.04?null:r()<.1?dataRuim(desde):desde];});
  const semCidade=new Set(cRuim.filter(c=>c[4]===null).map(c=>c[0]));
  const vRuim=vendas.map(v=>{const [id,data,cl,cid,pr,q,valor]=v;return [id,r()<.09?dataRuim(data):data,cl,!semCidade.has(cl)&&r()<.03?null:r()<.09?caixa(cid):cid,pr,q,r()<.015?null:valor];});
  for(let k=0;k<40;k++){const i=Math.floor(r()*vRuim.length);vRuim.splice(i+1,0,vRuim[i].slice());}   /* 40 vendas lançadas duas vezes: fecha 5.000 linhas */
  const pRuim=produtos.map(p=>{const [id,nome,c,preco]=p;return [id,r()<.14?caixa(nome):nome,r()<.1?caixa(c):c,preco];});
  const monta=(v,c,p)=>({vendas:{colunas:['id','data','cliente_id','cidade','produto_id','quantidade','valor'],linhas:v},
   clientes:{colunas:['id','nome','telefone','email','cidade','segmento','desde'],linhas:c},
   produtos:{colunas:['id','nome','categoria','preco'],linhas:p}});
  return [monta(vendas,clientes,produtos),monta(vRuim,cRuim,pRuim)];
 })();
