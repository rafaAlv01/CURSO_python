"""
HERANÇA MULTIPLA

    O Python oferece suporte completo à herança múltipla, permitindo que uma subclasse herde diretamente de duas ou mais superclasses (ex: class D(B, C): ...)

    Quer dizer que no Python, uma classe pode estender várias outras classes.

    Herança simples:
        Animal -> Mamifero -> Humano -> Pessoa -> Cliente

    Herança múltipla e mixins(mixin é uma classe que não faça parte dessa família.)

        Log -> FileLog (a classe Log herda de Filelog para fazer coisas em arquivos)
        Animal -> Mamifero -> Humano -> Pessoa -> Cliente
        Cliente(Pessoa, FileLog)

    O Problema do Diamante
        Ocorre quando duas superclasses paralelas (ex: B e C) herdam de uma mesma classe base A, e uma subclasse inferior D herda de ambas. Se B e C sobrescreverem um método pong(), qual versão D executará ao chamar self.pong()?

                A (ping)
               / \\
              B   C  (ambas definem pong)
               \\ /
                D (pingpong)

    A Solução via MRO(Method Resolution Order) e C3 Linearization

        https://en.wikipedia.org/wiki/C3_linearization

        O Python resolver qualquer ambiguidade utilizando o MRO, que lineariza a árvore de herança em uma tupla estrita de busca armazenada no atributo __mro__ da classe.

        O MRO é calculado pelo algoritmo C3 Linearization, que garante três propriedades fundamentais:
            1. As subclasses são sempre pesquisadas antes de suas superclasses.
            2. Múltiplas superclasses são pesquisadas na ordem exata em que são listadas na declaração da classe (ex.: class D(B, C): busca B antes de C).
            3. Se houver opções válidas para a próxima classe, escolhe-se a que atenda ao primeiro pai.

        Quando 'super().metodo()' é chamado dentro de uma classe da hierarquia, o Python não chama necessariamente a classe pai direta, mas sim a próxima classe presente na lista do __mro__.

    MIXINS E CLASSES ABSTRATAS (ABCs)
        Para evitar complexidade descontrolada da herança múltipla convencional, a arquitetura moderna em Python utiliza dois padrões bem definidos:

            A) Classes Abstratas(Abstract Base Classes - ABCs)
                Definidas herdando abc.ABC e utilizando o decorador @abstractmethod, as ABCs declaram interfaces formais. O Python impede que uma subclasse seja instanciada a menos que ela implemente obrigatoriamente todos os métodos abstratos exigidos.

            B) Mixin Classes
                Um mixin é uma classe projetada exclusivamente para empacotar e reutilizar métodos em múltiplas subclasses não relacionadas.
                    Características: Não definem um novo tipo conceitual, não deve ser instanciado sozinho e não deve manter estado próprio.
                    Convenção: Deve obrigatoriamente usar o sufixo ...Mixin em seu nome (ex: SetOnceMappingMixin).

            C) Subclasses Virtuais (Goose Typing)
                Uma classe pode ser reconhecida como subclasse de uma ABC sem precisar herdar dela explicitamente no __mro__. Basta registrá-la chamando ABC.register(MinhaClasse). A classe registrada torna-se uma subclasse virtual, sendo validada por isintance() e issubclass(), mas mantendo seu __mro__ limpo.
"""

########### EXEMPLO 1 - MRO ##############
class A:
    ...

    def quem_sou(self):
        print('A')


class B(A):
    ...

    # def quem_sou(self):
    #     print('B')


class C(A):
    ...

    def quem_sou(self):
        print('C')


class D(B, C):
    ...

    def quem_sou(self):
        print('D')


d = D()
d.quem_sou()
#print(D.__mro__)
print(D.mro())

############## Exemplo 2 ###############

print()
############## Abstract ##################
import abc

class RepositorioAbstrato(abc.ABC):
    @abc.abstractmethod
    def add(self, produto):
        pass
    @abc.abstractmethod
    def get(self, sku):
        pass