"""
CLASSES DECORADORAS

    Um decorador de classe é uma função ou objeto invocável (callable) que recebe uma classe como argumento, inspeciona ou modifica essa classe, e rotorna a classe alterada ou uma nova classe em seu lugar.

    Sintaticamente, ele é aplicado utilizando o caractere @ imediatamente acima da instrução class:
        @meu_decorador
        class MinhaClasse:
            pass
    Isso equivale semanticamente a definir a classe normalmente e, em seguida, reatribuir seu nome com o resultado do decorador:
        MinhaClasse = meu_decorador(MinhaClasse)

    MOMENTO DE EXECUÇÃO (Import Time)
        Uma caracteristica fundamental dos decoradores de classe é que eles são executados imediatamente no momento da importação do módulo (import time).
        O interpretador Python executa o corpo da classe primeira para construir o objeto de classe. Logo em seguida, ele passa esse objeto de classe recém-criado para a função decoradora, permitindo que ela faça cirurgias, adicione atributos ou modifique seus métodos antes que intâncias dessa classe comecem a ser criadas.

    CASOS DE USO PRINCIPAIS
        1. Configuração de Descritores e Atributos:
            - Quando utilizamos descritores de atributos (como para validação de campos), o descritor muitas vezes não sabe qual nome de variável foi atribuído na classe. Um decorador de classe pode iterar pelo dicionário interno da classe (cls.__dict__), identificar os descritores e injetar automaticamente seus nomes de armazenamento (strorage_name).
        2. Completar Interfaces Automaticamente (functools.total_ordering):
            - Um dos decoradores de classe mais conhecidos da biblioteca padrão é o @total_ordering. Ao implementar apenas o método __eq__ e mais um operador de comparação (como __lt__), o decorador intercepta a classe e gera automaticamente as outras comparações ricas (__le__, __gt__, __ge__, __ne__).
        3. Patching e Reescrita de Comportamentos:
            - É possível reescrever métodos especiais, como __getattribute__, para adicionar logging ou controle de acesso aos atributos da classe de forma direta, sem precisar alterar a hierarquia de herança.

    DECORADORES DE CLASSE VS METACLASSES
        Os decoradores de classe oferecem uma alternativa muito mais simples e direta do que as metaclasses ou a herança múltipla com mixins para personalizar classes no momento de sua criação:
            - Simplicidade:
                Não alteram a estrutura de metamodelos nem introduzem complexidade na resolução do MRO.
            - Limitação de Escopo (Herança):
                A principal diferença em relação a uma metaclass é que o decorador de classe atua apenas sobre a classe específica na qual foi aplicado. As subclasses dessa classe decorada não herdam automaticamente as modificações feitas pelo decorador. Em contrapartida, as metaclasses afetam recursivamente toda a árvore de subclasses descendentes.

    CRIANDO DECORADORES IMPLEMENTADOS COMO CLASSES
        É possível criar um decorador usando uma classe em vez de uma função. Para que um objeto de classe funcione como decorador de funções e métodos, ele precisa implementar:
            1. __call__()
                Para responder à chamada do objeto decorado como uma função invocável.
            2. __get__()
                Se o decorador for aplicado a métodos de instância, ele precisa implementar o protocolo de descritores com __get__() e usar types.MethodType(self, intance) para retornar um bound method vinculado ao parâmetro self da instância, caso contrário a chamada do método falhará por falta de argumentos.
"""
############ PRIMEIRA FORMA ###########
class Multiplicar:
    def __init__(self, func):
        self.func = func
        self._multiplicador = 10

    def __call__(self, *args, **kwargs):
        result = self.func(*args, **kwargs)
        return result * self._multiplicador

@Multiplicar
def soma(x, y):
    return x + y

resultado = soma(2, 4)
print(f'Multiplicar: {resultado}')

############# SEGUNDA FORMA ############
class MultiplicarV2:
    def __init__(self, multiplicador):
        self._multiplicador = multiplicador

    def __call__(self, func):
        def interna(*args, **kwargs):
            result = func(*args, **kwargs)
            return result * self._multiplicador
        return interna

@MultiplicarV2(5)
def soma_2(x, y):
    return x + y

resultado = soma_2(2, 4)
print(f'MultiplicarV2(5): {resultado}')