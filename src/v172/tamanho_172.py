"""1.7.2 · correções do primeiro teste da 1.7.1 (David, 01/01/2027).
1. Tamanho: o boneco do editor de animação é de 1% a 9% maior que o do jogo, e os movimentos da 1.7.1 foram gravados
   sem descontar isso (o jogador crescia na máquina, no arquivo, na água...). Agora cada pessoa é reduzida pela
   própria razão (conv.py, Pessoa.escala) e os clipes de anim/ entram por cima dos antigos.
2. Altura sentada refeita para o tamanho certo: as mãos continuam no mesmo ponto da mesa (ajuste.json e ajuste_jog.json).
3. O criado-mudo da cafeteira (2º andar) dizia "Arquivo": o nome original do modelo começa com "Cabinet"."""
import json, os, re, sys
import hcmod
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v171'))
import movimentos_171 as mov


def aplicar(h):
    mov.PASTA = os.environ.get('HC_ANIM') or os.path.join(AQUI, 'anim'); mov.motor_modelos = lambda m: m   # o motor já está na 1.7.1
    h = mov.clipes(h)
    aj = json.load(open(os.path.join(AQUI, 'ajuste.json'), encoding='utf-8')); jo = json.load(open(os.path.join(AQUI, 'ajuste_jog.json'), encoding='utf-8'))

    def tabelas(t):
        for nome, v in (('HC_AJUSTE_SENTADO', aj), ('HC_AJUSTE_JOG', jo)):
            t, n = re.subn(r'const ' + nome + r'=\{[^}]*\};', lambda _: 'const ' + nome + '=' + hcmod.bruto(json.dumps(v, ensure_ascii=False)) + ';', t); assert n == 1, (nome, n)
        a = r'Gaveteiro|^Cabinet\b/i'; assert t.count(a) == 2, t.count(a)
        return t.replace(a, r'Gaveteiro|^Cabinet\b(?! Bed)/i')
    return hcmod.editar(h, 'const HC_AJUSTE_SENTADO={', tabelas, 'altura sentada e criado-mudo')
