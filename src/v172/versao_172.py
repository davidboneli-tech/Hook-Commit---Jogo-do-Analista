"""1.7.2 · número da versão na tela "Toque para começar", embaixo do "Criado por David Boneli" (David, 01/01/2027).
Quem manda é VERSAO em montar_172.py (o mesmo número usado no nome da build)."""
import os
from hcmod import trocar


def aplicar(h):
    v = os.environ['HC_VERSAO']
    return trocar(h, "autor.textContent='Criado por David Boneli';",
                  "autor.textContent='Criado por David Boneli';const versao=document.createElement('div');versao.textContent='Versão %s';versao.style.cssText='margin-top:3px;text-align:right;font-size:.82em;font-weight:500;opacity:.85';autor.append(versao);" % v, 'abertura versão')
