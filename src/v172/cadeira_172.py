"""1.7.2 · o colega que voltava para a mesa ficava sentando sem parar: quando a cadeira começava a girar para a mesa,
o passo "espera a cadeira abrir" recomeçava. Agora, depois que ele começa a sentar, não volta mais para a espera."""
from hcmod import trocar


def aplicar(h):
    h = trocar(h, "c.alvo=1;if(c.u<1||v.tc<.35){v.tc+=dt;", "if(!v.sentou){c.alvo=1;if(!(c.u<1||v.tc<.35))v.sentou=1;}if(!v.sentou){v.tc+=dt;", 'cadeira: senta uma vez só')
    return h
