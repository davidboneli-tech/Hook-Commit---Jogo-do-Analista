"""Número da versão na abertura. VERSAO vem de montar_180.py."""
import os
from hcmod import trocar


def aplicar(h):
    return trocar(h, "versao.textContent='Versão 1.7.2'", "versao.textContent='Versão %s'" % os.environ['HC_VERSAO'], 'abertura versão')
