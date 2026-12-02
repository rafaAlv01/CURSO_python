"""
__new__ e __init__

    __new__ (O CONSTRUTOR REAL)

        É o Dunder Method responsável por alocar o espaço e efetivamente construir a nova instância do objeto.
        
        É usado quando o programador quer fazer alguma coisa antes de criar a intancia e/ou depois de criar a instancia, mas antes da inicialização __init__ do objeto.
        
        PARAMETRO E ASSINATURA:
            É um método de classe especial (que não exige o decorador @classmethod) cujo primeiro argumento obrigatório é a própria classe(cls), seguido dos argumentos passados durante a instanciação.
        RETORNO:
            Deve obrigatoriamente retornar uma nova instancia. Na imensa maioria dos casos, ele delega a criação para super.__new__(cls) ou diretamente para object.__new__(cls).
        EXECUÇÃO CONDICIONAL DO __init__:
            O interpretador Python só invoca o método __init__ se o objeto retornado por __new__ for de fato uma instância da classe que está sendo construída (ou seja, se isinstance(novo_objeto, cls) for verdadeiro). Se __new__ retornar uma instância de outra classe ou um objeto pré-existente do cache, o __init__ é ignorado pelo interpretador.
            EX:
                # pseudo-code for object construction
                def object_maker(the_class, some_arg):
                    new_object = the_class.__new__(some_arg)
                    if isinstance(new_object, the_class):
                        the_class.__init__(new_object, some_arg)
                    return new_object
                # the following statements are roughly equivalent
                x = Foo('bar')
                x = object_maker(Foo, 'bar')
        
        CASOS DE USO __new__:
            1. Reaproveitamento e Cache de Instâncias (Padrão Singleton/Flyweight):
                Permite retornar uma instancia previamente criada e armazenada em cache em vez de gerar um novo objeto na memória.
            2. Criação de Objetos de Tipos Diferentes (Fábricas Flexíveis):
                Permite retornar instâncias de outras classes com base nos argumentos fornecidos na chamada.
            3. Instanciação Sem Executar o __init__:
                Em operações como a desserialização de dados (por exemplo, ao converter JSON em objetos), é possível criar uma instância "crua" e não-inicializada chamando diretamente Classe.__new__(Classe) e populando seus atributos em seguida com setattr().
            4. Metaprogramação e Subclasses Imutáveis:
                Customização na criação de tipos nativos ou estruturas imutáveis.

    __init__ (O INICIALIZADOR)

        Recebe a instância recém-criada pelo __new__ no parâmetro self e se encarrega de configurar seu estado inicial e atribuir seus atributos.

        PARAMETROS E ASSINATURA:
            É um método de instância normal, cujo primeiro argumento é obrigatoriamente self.

        RETORNO:
            É expressamente proibido de retornar qualquer valor diferente de None (tentar retornar um objeto lança um TypeError).

    FLUXO DE CONSTRUÇÃO DE UM OBJETO EM PYTHON

        1. Invoca o construtor
        2. Verifica o tipo do objeto retornado
        3. Se verdadeiro, invoca o inicializador
        4. Retorna a instância totalmente montada para a variável

"""
class A:
    def __new__(cls, *args, **kwargs): #usado quando o programador quer fazer alguma coisa antes de criar a intancia e/ou depois de criar a instancia
        print('Antes de criar a instancia')
        instancia = super().__new__(cls)
        print('Depois de criar a instancia')
        instancia.x = 13 #aqui, por exemplo, cria um atributo x com o valor 213. Assim, todas as instancias de A terão x=213
        return instancia

    def __init__(self, y):
        self.y = y
        print('Sou o init')

    def __repr__(self):
        return 'A()'

a = A('Lula')
print(a)
print(a.x)
print(a.y)

print()
#FLUXO DE CONSTRUCAO DE UM OBJETO EM PYTHON
class Exemplo:
    def __new__(cls, valor):
        print("1. __new__: Criando e alocando a instância na memória...")
        instancia = super().__new__(cls)
        return instancia

    def __init__(self, valor):
        print("2. __init__: Inicializando os atributos da instância criada...")
        self.valor = valor


obj = Exemplo(42)

# Saída:
# 1. __new__: Criando e alocando a instância na memória...
# 2. __init__: Inicializando os atributos da instância criada...