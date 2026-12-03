"""1.4.0 · ajustes das tarefas do computador (revisão de 26/11/2026, aprovados pelo David em 03/12/2026).
uso como módulo: h = tarefas_140.aplicar(h)   (depois do correcoes_140, antes do video_final_140)

O que muda (módulo de exercícios, importado pela campanha):
- Conferência: o "resto" do computador (105.60000000000001) e zeros no fim das casas (105.60) não reprovam mais.
  Um número com mais casas de verdade (105.6034) continua recusado.
- Tarefa com resposta alternativa aceita (def.alternativas): sn15, para quem arredonda as horas antes do custo.
- "Sem linha a mais" (exato) nas tarefas de escolha: imprimir todas as opções não passa mais.
- ex41, ex48 e bp3_4 ganham o caso do limite que a dica ensina.
- Textos: ex13, sn48, as 5 revisões do sênior ("sozinho(a)") e bp1_3 ("bom nisso"), sem gênero para o jogador.
- Calendário de 2026 (H11 = terça 03/11, N11 = 15/12, H36 = segunda 21/12): tp02, tp06, tp07, sn10, sn37, sn47 e sn48
  com datas coerentes com a cena em que aparecem; as respostas certas continuam as mesmas (sn48 e tp02/tp07 com as datas novas).
- pl50, sn03 e sn18 eram da Helena, que está de licença nesse trecho: passam para Eduardo, Bianca e Tereza.
O formato do save não muda."""
import re, base64

EXATO = ['ex08', 'ex11', 'ex12', 'ex13', 'ex14', 'ex15', 'ex16', 'ex17', 'ex18', 'ex19', 'ex20', 'pl30', 'sn10',
         'bp0_2', 'bp1_2', 'bp2_2', 'bp3_2', 'bp4_2', 'bp5_2', 'bp6_2', 'bp7_2']


def _troca(t, a, b, n=1, onde=''):
    c = t.count(a)
    assert c == n, 'tarefas_140: texto mudou em %s: esperava %d, achei %d: %s' % (onde, n, c, a[:100])
    return t.replace(a, b)


def corrigir_modulo(t):
    assert 'HC_TAREFAS_140' not in t, 'tarefas_140 já aplicado'
    # 1. conferência: resto do computador e zeros no fim das casas
    t = _troca(t, ".replace(/(\\d),(\\d)/g,'$1.$2').replace(/(\\d+)\\.0+(?!\\d)/g,'$1');",
               ".replace(/(\\d),(\\d)/g,'$1.$2').replace(/-?\\d+\\.\\d{9,}/g,x=>String(Number(Number(x).toFixed(8)))).replace(/(\\d+)\\.0+(?!\\d)/g,'$1').replace(/(\\d+\\.\\d*?[1-9])0+(?![\\d.])/g,'$1');",
               onde='normalizarLinha')
    # 2. resposta alternativa: avaliarSaida passa a tentar def.alternativas
    t = _troca(t, "export function avaliarSaida(def,saida,codigo=''){", "function avaliarSaida0(def,saida,codigo=''){", onde='avaliarSaida')
    # 3. textos e dados
    t = _troca(t, 'até 0 dia é \\"em dia\\", até 30 dias é \\"atrasado\\" e acima disso vai para \\"cobrança\\".',
               'sem atraso (0 dia) é \\"em dia\\", de 1 a 30 dias é \\"atrasado\\" e acima de 30 vai para \\"cobrança\\".', onde='ex13')
    t = _troca(t, '["DET05", "Detergente 500ml", 2], ["PAP12", "Papel Higiênico 12un", 7]], "modelo": "SELECT ___, ___, ___\\nFROM estoque',
               '["DET05", "Detergente 500ml", 2], ["PAP12", "Papel Higiênico 12un", 7], ["SAB05", "Sabão em Pó 1kg", 5]], "modelo": "SELECT ___, ___, ___\\nFROM estoque', onde='ex41')
    t = _troca(t, '"rows": [["Paula", 22, 1], ["Bruno", 17, 1], ["Carla", 30, 0], ["Fábio", 19, 1], ["Elisa", 45, 1], ["André", 28, 1]]',
               '"rows": [["Paula", 22, 1], ["Bruno", 17, 1], ["Carla", 30, 0], ["Fábio", 19, 1], ["Elisa", 45, 1], ["André", 28, 1], ["Gabriel", 18, 1]]', onde='ex48 linhas')
    t = _troca(t, '"resultado": [["André", 28], ["Elisa", 45], ["Fábio", 19], ["Paula", 22]]',
               '"resultado": [["André", 28], ["Elisa", 45], ["Fábio", 19], ["Gabriel", 18], ["Paula", 22]]', onde='ex48 resultado')
    t = _troca(t, '"hints": ["Horas no mês = minutos da semana × semanas / 60.", "Custo = horas × custo da hora.", "round(..., 2) nos dois."]',
               '"hints": ["Horas no mês = minutos da semana × semanas / 60.", "Custo = horas × custo da hora.", "round(..., 2) nos dois. O mais preciso é calcular o custo com as horas sem arredondar e arredondar só no fim."]', onde='sn15 dica')
    t = _troca(t, '"esperado": ["horas_mes: 13.33", "custo_mes: 600.0"]',
               '"esperado": ["horas_mes: 13.33", "custo_mes: 600.0"], "alternativas": [["horas_mes: 13.33", "custo_mes: 599.85"]]', onde='sn15 alternativa')
    t = _troca(t, 'A primeira revisão conta a partir de hoje, 03/11/2026.',
               'A primeira revisão é 30 dias depois de hoje (21/12/2026).', onde='sn48')
    # 3b. calendário de 2026 (a H11 é a terça 03/11; N11 é 15/12; a H36 é a segunda 21/12). Mesmas respostas certas.
    t = _troca(t, 'hoje = date(2026, 11, 3)', 'hoje = date(2026, 12, 21)', onde='sn48 hoje')
    t = _troca(t, '"esperado": ["revisao 1: 03/12/2026", "revisao 2: 02/01/2027", "revisao 3: 01/02/2027"]',
               '"esperado": ["revisao 1: 20/01/2027", "revisao 2: 19/02/2027", "revisao 3: 21/03/2027"]', onde='sn48 esperado')
    #   tp02 (bloco da H10, antes da terça 03/11): as terças do admin em outubro
    t = _troca(t, '\\"data\\": [\\"04/11\\", \\"06/11\\", \\"11/11\\", \\"13/11\\", \\"18/11\\"]',
               '\\"data\\": [\\"13/10\\", \\"15/10\\", \\"20/10\\", \\"22/10\\", \\"27/10\\"]', onde='tp02 datas')
    t = _troca(t, '"esperado": ["04/11: 09:12", "11/11: 09:12", "18/11: 09:12"]',
               '"esperado": ["13/10: 09:12", "20/10: 09:12", "27/10: 09:12"]', onde='tp02 esperado')
    #   tp07: as mesmas terças do log
    t = _troca(t, '\\"data\\": [\\"04/11\\", \\"11/11\\", \\"18/11\\"]', '\\"data\\": [\\"13/10\\", \\"20/10\\", \\"27/10\\"]', onde='tp07 datas')
    t = _troca(t, '"esperado": ["04/11: 19", "11/11: 20", "18/11: 21"]', '"esperado": ["13/10: 19", "20/10: 20", "27/10: 21"]', onde='tp07 esperado')
    #   tp06: as ligações caíam em sábado (calendário de 2025); um dia antes = terça a sexta de 2026
    i = t.index('"tabela": "ligacoes"'); j = t.index('"rows": [[', i); k = t.index(']]', j) + 2
    linhas = t[j:k]
    for a, b in [('04/11', '03/11'), ('05/11', '04/11'), ('06/11', '05/11'), ('07/11', '06/11'), ('11/11', '10/11'), ('12/11', '11/11'),
                 ('13/11', '12/11'), ('14/11', '13/11'), ('18/11', '17/11'), ('19/11', '18/11'), ('20/11', '19/11'), ('21/11', '20/11'), ('25/11', '24/11')]:
        linhas = linhas.replace('["' + a + '"', '["' + b + '"')
    assert linhas.count('"') == t[j:k].count('"') and '"07/11"' not in linhas and '"25/11"' not in linhas, 'tp06 datas'
    t = t[:j] + linhas + t[k:]
    #   sn10 (bloco da H27): versões do relatório da reunião de dezembro
    t = _troca(t, '\\"salvo_em\\": [\\"2026-10-02 10:15\\", \\"2026-10-03 18:40\\", \\"2026-10-05 09:05\\", \\"2026-10-05 16:30\\"]',
               '\\"salvo_em\\": [\\"2026-12-01 10:15\\", \\"2026-12-02 18:40\\", \\"2026-12-03 09:05\\", \\"2026-12-03 16:30\\"]', onde='sn10 datas')
    #   sn37 (bloco da H33): as duas últimas semanas do piloto (+28 dias: mesmos dias da semana)
    t = _troca(t, '\\"prometida\\": [\\"2026-11-03\\", \\"2026-11-04\\", \\"2026-11-05\\", \\"2026-11-06\\", \\"2026-11-10\\", \\"2026-11-11\\", \\"2026-11-12\\", \\"2026-11-13\\"]',
               '\\"prometida\\": [\\"2026-12-01\\", \\"2026-12-02\\", \\"2026-12-03\\", \\"2026-12-04\\", \\"2026-12-08\\", \\"2026-12-09\\", \\"2026-12-10\\", \\"2026-12-11\\"]', onde='sn37 prometida')
    t = _troca(t, '\\"entregue\\": [\\"2026-11-03\\", \\"2026-11-05\\", \\"2026-11-05\\", \\"2026-11-06\\", \\"2026-11-10\\", \\"2026-11-11\\", \\"2026-11-12\\", \\"2026-11-12\\"]',
               '\\"entregue\\": [\\"2026-12-01\\", \\"2026-12-03\\", \\"2026-12-03\\", \\"2026-12-04\\", \\"2026-12-08\\", \\"2026-12-09\\", \\"2026-12-10\\", \\"2026-12-10\\"]', onde='sn37 entregue')
    #   sn47 (bloco da H36): arquivos do projeto com datas do fim do piloto até a ata de 18/12 (mesma ordem)
    t = _troca(t, '\\"data\\": [\\"2026-11-03\\", \\"2026-10-05\\", \\"2026-10-31\\", \\"2026-10-20\\", \\"2026-10-02\\", \\"2026-10-15\\"]',
               '\\"data\\": [\\"2026-12-18\\", \\"2026-12-03\\", \\"2026-12-11\\", \\"2026-12-04\\", \\"2026-11-30\\", \\"2026-11-27\\"]', onde='sn47 datas')
    # 3c. Helena de licença (N05 → H30): as três tarefas dela nesse período passam para quem está no escritório
    for tid, titulo, dono in [('pl50', 'O ponto de partida do piloto', 'eduardo'), ('sn03', 'O mesmo período nas duas bases', 'bianca'), ('sn18', 'Padrão ou acaso?', 'tereza')]:
        t = _troca(t, '"id": "%s", "title": "%s", "owner": "helena"' % (tid, titulo), '"id": "%s", "title": "%s", "owner": "%s"' % (tid, titulo, dono), onde=tid + ' dono')
    t = _troca(t, 'Corrijo sozinho(a) e não comento nada', 'Corrijo por conta própria e não comento nada', n=5, onde='revisões do sênior')
    t = _troca(t, 'Pode contar pra mim? Você sempre foi bom nisso.', 'Pode contar pra mim? Você sempre mandou bem nisso.', onde='bp1_3')
    t = _troca(t, '\\"dias_para_vencer\\": [6, 30, 9, 45, 3, 12],', '\\"dias_para_vencer\\": [6, 30, 9, 45, 3, 10],', onde='bp3_4')
    # 4. exato e a nova avaliarSaida (declarações de função sobem; o laço roda depois de tudo montado)
    t += ("\n/* [1.4.0 · HC_TAREFAS_140] tarefas de escolha: imprimir todas as opções não passa; resposta alternativa aceita */\n"
          "const HC_TAREFAS_140=new Set(" + repr(EXATO).replace("'", '"') + ");\n"
          "for(const m of [...missions,...BIO_TAREFAS])if(HC_TAREFAS_140.has(m.id))m.exato=true;\n"
          "export function avaliarSaida(def,saida,codigo=''){const r=avaliarSaida0(def,saida,codigo);if(r.approved||!Array.isArray(def.alternativas))return r;"
          "for(const alt of def.alternativas){const r2=avaliarSaida0({...def,esperado:alt},saida,codigo);if(r2.approved)return r2;}return r;}\n")
    return t


def aplicar(h):
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'trama_130'))
    from trama_lib import Build
    b = Build.__new__(Build); b.h = h
    marca = 'export function avaliarSaida('
    b.gravar_importado(marca, corrigir_modulo(b.importado(marca)))
    return b.h
