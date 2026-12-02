"""
METACLASSE

    "A classe de uma classe"

    metaclasse ainda está acima de object.

    No modelo de dados Python, tudo é um objeto - e isso inclui as próprias classes. Da mesma forma que uma classe normal define como criar e comportar instâncias de objetos, uma metaclasse define como criar e comportar classes.

    type é quem gera a sua classe. A classe é uma instância de type. type é uma metaclasse.

    FUNCIONAMENTO
        Por padrão, a metaclasse de todas as classes de Python é a classe nativa type.
        Quando você define uma classe com a instruição class, o Python executa o corpo dessa instrução no momento de importação (import time) e, em seguida, chama a metaclasse type para construir o objeto de classe. Exemplificação nos códigos abaixo.

            class MinhaClasse:
                x = 42

            # É equivalente a chamar a metaclasse type diretamente:
            MinhaClasse = type("MinhaClasse", (object,), {"x": 42})
            print(type(MinhaClasse)) #retorna: <class 'type'>

        A chamada dinâmica para type(name, bases, dict) aceita três argumetnos:
            1. name: Nome da classe em formato de string.
            2. bases: Tupla contendo as superclasses de onde ela herda.
            3. dict: Dicionário contendo os atributos e métodos do namespace da classe.

    COMO CRIAR E APLICAR UMA METACLASSE PERSONALIZADA
        Para definir uma metaclasse customizada, cria-se uma classe que herda de type. Em seguida, conecta-se essa metaclasse à classe desejada por meio do argumento de palavra-chave metaclass= na declaração class:

            # 1. Definição da Metaclasse (herda de type)
            class MinhaMeta(type):
                def __init__(cls, name, bases, clsdict):
                    super().__init__(name, bases, clsdict)
                    print(f"Classe '{name}' foi criada e interceptada pela metaclasse!")

            # 2. Uso da Metaclasse
            class MinhaClasse(metaclass=MinhaMeta):
                pass
                
    O CICLO DE VIDA DE CRIAÇÃO DE UMA CLASSE VIA METACLASSE
        Uma metaclasse possui quatro métodos especiais primordiais que controlam diferentes etapas da construção de classes e objetos:
            1. __prepare__(cls, name, bases)
                - Executado antes de avaliar o corpo da classe
                - Deve retornar um objeto de mapeamento(como um OrderedDict) que o interpretador utilizará para preencher o namespace enquanto lê a classe.
                - CASO DE USO: capturar a ordem exata em que atributos e métodos foram definidos no arquivo de código fonte.
            2. __new__(cls, name, bases, clsdict) -> cria a nova classe
                - Invocado após a avaliação do corpo da classe para alocar e construir o objeto de classe na memória.
                - Permite modificar a lista de superclasses(bases) ou alterar o dicionário de atributos(clsdict) antes que a classe seja efetivamente instanciada.
            3. __init__(cls, name, bases, clsdict)
                - Executado após a criação da classe pelo __new__ .
                - Usado para inspecionar a classe pronta, validar nomes de atributos, registrar métodos ou injetar novas propriedades.
            4. __call__(cls, *args, *kwargs) -> cria e inicializa a instância.
                - Intercepta a instanciação da classe gerenciada (quando o desenvolvedor executa obj = MinhaClasse()).
                - CASO DE USO: padrões de criação de instâncias como Singleton(garantir uma única instancia), Caching/Flyweight ou proibir a criação de instâncias diretas.

    APLICAÇÕES NO MUNDO REAL
        As metaclasses são a espinha dorsal de diversas bibliotecas avançadas e frameworks:
            - ORMs (Object-Relational Mappers):
                Usadas no Django ORM e SQLAlchemy para mapear os atributos definidos em modelos (ex: nome = models.CarField()) para tabelas e colunas de banco de dados.
            - Classes Abstratas (ABCs):
                A classe abc.ABCMeta utiliza uma metaclasse para impedir a instanciação de classes incompletas e verificar a implementação de @abstractmethod
            - Validação Automática de Modelos:
                Para garantir convenções de nomenclatura de métodos ou imutabilidade de atributos.
            
    AVISO DA COMUNIDADE:
        Tim Peters e Alex Martelli ressaltam que as metaclasses são um recurso de "magia profunda". A menos que esteja desenvolvendo um framework extensível ou uma biblioteca complexa, prefira usar DECORADORES DE CLASSE ou a herança comum, mantendo seu código mais simples e legível.
"""
#object acima
#class Foo:
#    ...

Foo = type('Foo', (object,), {}) #isso é a mesma coisa que class Foo: ...
f = Foo()
print(type(f), type(Foo))

print()
############### EXEMPLO 1 ###################
def meu_repr(self):
    return f'{type(self).__name__}({self.__dict__})'


class Meta(type): #a metaclass cria a classe.
    def __new__(mcs, name, bases, dct): #cria a classe
        print('METACLASS NEW') #aparece no terminal antes de criar o objeto, pq ta criando a classe.
        cls = super().__new__(mcs, name, bases, dct)
        cls.attr = 1234
        cls.__repr__ = meu_repr

        if 'falar' not in cls.__dict__ or \
                not callable(cls.__dict__['falar']):
            raise NotImplementedError('Implemente falar')

        return cls

    def __call__(cls, *args, **kwargs):
        instancia = super().__call__(*args, **kwargs)

        if 'nome' not in instancia.__dict__:
            raise NotImplementedError('Crie o attr nome')

        return instancia


class Pessoa(metaclass=Meta):
    # falar = 123

    def __new__(cls, *args, **kwargs):
        print('MEU NEW')
        instancia = super().__new__(cls)
        return instancia

    def __init__(self, nome):
        print('MEU INIT')
        self.nome = nome #se comentar esse linha, a excecao da linha 100 é lançada.

    def falar(self):
        print('FALANDO...')


p1 = Pessoa('Rafael')
p1.falar()