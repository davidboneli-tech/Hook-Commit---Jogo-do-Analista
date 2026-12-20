"""Pedido do David, 18/12/2026: "a história tem muito trocadilho com o tema do jogo ('média', 'análise')...
se o contexto pede tudo bem, senão fica chato e estranho... manere, palavras do dia a dia sem excesso".

Revisei as 75 falas da história que usam palavra de dados. Quase todas são de cena de trabalho
(o assunto pede). Aqui saem só as que forçavam o trocadilho fora de hora.
O HookZap foi revisado à parte, em hookzap_textos_160.py.
"""
import hcmod

TEXTOS = [
    # H09 · Helena explicando o funil: "o funil mente" virava frase de efeito
    ('Se misturar mês com mês, o funil mente sem ninguém perceber.',
     'Se misturar mês com mês, o resultado sai errado sem ninguém perceber.'),
    # Renata respondendo sobre organizar o trabalho
    ('Aprendi com o pessoal de dados: antes de correr, pergunta o que vem primeiro. Funciona com planilha e com gente.',
     'Aprendi com vocês: antes de sair correndo, pergunta o que vem primeiro. Serve pra quase tudo na vida.'),
    # Patrícia sobre avisar reclamação e elogio
    ('Aviso na hora. E aviso também quem elogiar. Cliente satisfeito também é dado.',
     'Aviso na hora. E aviso também quem elogiar, porque cliente feliz também merece atenção.'),
    # conversa de ambiente da Patrícia
    ('Principalmente porque agora eu sei o que ele não mostra. A média não me engana mais.',
     'Principalmente porque agora eu sei o que ele não mostra. Não me pega mais desprevenida.'),
    # papo do Arnaldo (escolha do jogador)
    ('Caderno também é dado.', 'Caderno bom vale ouro.'),
    # conversa do bebedouro com o Sérgio (biografia do estoque)
    ('Então sabe que planilha mente.', 'Então você já ouviu muito “no sistema tem”.'),
    ('Vim aprender a planilha não mentir.', 'Vim aprender a conferir antes de confiar.'),
]


def aplicar(h):
    for i, (a, b) in enumerate(TEXTOS):
        h = hcmod.trocar(h, a, b, 'trocadilho %d' % (i + 1))
    return h
