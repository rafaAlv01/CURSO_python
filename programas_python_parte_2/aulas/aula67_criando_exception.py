"""
Criando Exceptions em Python Orientado a Objetos
    
    Para criar uma Exception em Python, você só precisa herdar de alguma exceção da linguagem.
    A recomendação da doc é herdar de Exception.
        https://docs.python.org/3/library/exceptions.html

    Criando exceções (comum colocar Error ao final)

    Levantando (raise) / Lançando (throw) exceções -> tudo a mesma coisa.

    Relançando exceções:
        Quando o programador ainda quer relançãr a exceção porque alguém pode tratar essa exceção em algum lugar do programa.

    Adicionando notas em exceções (3.11.0)
        É possível usar o método .add_note para introduzir NOTAS na exceção. Pode ser usado para sinalizar desenvolvedores de que algo deu errado em tal ponto por x motivo.
"""
class MeuError(Exception): #colocando Error no fnal.
    ...

class OutroError(Exception): #colocando Error no fnal.
    ...

def levantar():
    exception_ = MeuError('A', 'B', 'C')
    exception_.add_note('Olha a nota 1')
    exception_.add_note('Desenvolvedor tal, você errou isso')
    raise exception_ #lança excecao

try: #trata excecao
    levantar()
except (MeuError, ZeroDivisionError) as error:
    print(error.__class__.__name__)
    print(error.args)
    print() #até aqui aparece no inicio do terminal.
    exception_ = OutroError('Vou lançar de novo')
    exception_.add_note('Mais uma nota. Lembrando que elas aparecem no traceback seguindo a lógica de pilhas.')
    exception_.__notes__ += error.__notes__.copy() #exception.__note__ = ['Mais uma nota. Lembrando...'] + ['Olha a nota 1', 'Desenvolvedor tal, você errou isso']

    raise exception_ from error  #LANÇANDO A EXCEÇÃO OutroError DA EXCEÇÃO ANTERIOR (error). É UMA NOVA MENSAGEM; CRIA NOVO TIPO DA EXCECAO; CRIA NOVO NÓ NO TRACEBACK.