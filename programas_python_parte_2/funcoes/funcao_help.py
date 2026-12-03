"""
help()

    A função help() ativa o sistema de documentação integrado do Python para explicar como utilizar determinado módulo, classe, função ou método.
        - Ao executar help(objeto) (como help(fatorial)), o interpretador lê o texto armazenado no atributo __doc__ (a docstring) do objeto e exibe uma tela com a assinatura e a descrição formatadas.

        - Se chamada no console interativo sem argumentos (help()), ela abre um utilitário de ajuda interativo para navegar pela documentação da linguagem.
"""
from ferramentas import type_hint
#para executar o codigo, dentro de programas_python_parte_2, execute usando o -m .

help(type_hint)