"""
Enum

    Enumeração na programação, são usadas em ocasiões onde temos um determinado número de coisas para escolher.
    Enums têm membros(grupo de coisas) e seus valores são constantes.
    Enums em Python:
        São um conjunto de nomes simbólicos (membros) ligados a valores únicos
        Podem ser iterados para retornar seus membros canônicos na ordem de definição

    enum.Enum é a superclasse para suas enumerações. Mas também pode ser usada diretamente (mesmo assim, Enums não são classes normais em Python).

    Você poderá usar seu Enum com type annotations, com isinstance e outras coisas relacionadas com tipo.

    Para obter os dados:
        membro = Classe(valor), Classe['chave']
        chave = Classe.chave.name
        valor = Classe.chave.value

    O Enum é destacado em Fluent Python como um dos raros exemplos de metaclasses embutidas na biblioteca padrão da linguagem (junto com type e abc.ABCMeta).
    Isso significa que a criação de uma classe de enumeração utiliza metaprogramação por trás dos panos para registrar os membros como atributos imutáveis e controlar o comportamento do tipo.

    Em vez de espalhar strings mágicas ou números soltos pelo código (como "pendente", "pago", "cancelado" ou 1, 2, 3), um Enum agrupa esses estados ou opções em um tipo próprio, evitando erros de digitação e deixando a intenção explícita.
    
"""
import enum 

################# EXEMPLO 1 - sem declarar usualmente a classe ###############
Direcoes = enum.Enum('Direcoes', ['ESQUERDA', 'DIREITA']) #nome da classe, valores. METACLASSE.
print(Direcoes(1))
print(Direcoes['ESQUERDA'])
print(Direcoes.ESQUERDA)
print(Direcoes(1).name, Direcoes.ESQUERDA.value) #numerando
print()

def mover(direcao: Direcoes): #direcao: Direcoes -> direcao é do tipo Direcoes.
    if not isinstance(direcao, Direcoes):
        raise ValueError('Direção não encontrada')
    print(f'Movendo para {direcao}')


mover(Direcoes.ESQUERDA)
mover(Direcoes.DIREITA)
#mover('lado')

print()
################# EXEMPLO 2 - declarando a classe que herda de enum.Enum ###############
class StatusPedido(enum.Enum):
    PENDENTE = enum.auto() #chave=valor
    PAGO = enum.auto()
    CANCELADO = enum.auto() #enum.auto() gera a sequencia dos valores.

"""
Cada membro de um Enum é uma instância da própria classe de enumeração (isinstance(StatusPedido.PAGO, StatusPedido) é True), com dois atributos principais:

    .name: o nome do membro como string ("PAGO").

    .value: o valor atribuído na definição (2).
"""
status = StatusPedido.PAGO

print(status)         # StatusPedido.PAGO
print(status.name)    # "PAGO"
print(status.value)   # 2