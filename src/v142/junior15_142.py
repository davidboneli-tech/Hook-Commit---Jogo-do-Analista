"""1.4.2 · Júnior: tira 15 tarefas do começo (pedido do David, 13/12/2026).

Saem da sequência: ex01 ex02 ex03 ex04 ex05 ex06 ex08 ex09 ex11 ex12 ex13 ex14 ex16 ex17 ex18.
Ficam porque estão ligadas à trama ou a tarefas depois:
  ex07 e ex10 (dona Cida, H03), ex15 (a ex30 reusa a regra da Renata), ex19 (Patrícia, H06).
As tarefas continuam em EXERCICIOS (saves antigos não quebram); só deixam de ser pedidas.
A dica da Helena (FALA_MODELO) passa da EXERCICIOS[0] para a primeira tarefa da sequência.
"""
import hcmod

ANTES = ("const SEQUENCIA=[['H01',['ex01','ex02','ex03']],['H02',['ex04','ex05','ex06']],['H03',['ex07','ex10','ex08']],['H04',['ex09','ex11','ex12']],\n"
         " ['H05',['ex14','ex15','ex13']],['H06',['ex19','ex16','ex17','ex18','ex20']],")
DEPOIS = ("const SEQUENCIA=[['H01',[]],['H02',[]],['H03',['ex07','ex10']],['H04',[]],\n"
          " ['H05',['ex15']],['H06',['ex19','ex20']],")


def aplicar(h):
    h = hcmod.trocar(h, ANTES, DEPOIS, '1.4.2 júnior sem 15 tarefas')
    h = hcmod.trocar(h, "if(def.id===EXERCICIOS[0].id)h+='<p class=\"hc-ex-helena\">",
                     "if(def.id===ORDEM[0])h+='<p class=\"hc-ex-helena\">",
                     '1.4.2 dica da Helena na primeira tarefa que sobrou')
    return h
