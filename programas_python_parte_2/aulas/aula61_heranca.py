"""
Herança

    DICA:
        USE HERANÇA COM MODERAÇÃO. EVITE CADEIAS LONGAS, POIS TORNA A EXECUÇÃO COMPLEXA.

    A herança é um dos mecanismos centrais da POO. Ela permite criar novas classes (subclasses) com base em classes pré-existentes (superclasses ou classes pai), promovendo o reuso de código e a definição de hierarquia e tipos no sistema.

    CONCEITO FUNDAMENTAL E SINTAXE
        Uma subclasse herda automaticamente todos os atributos e métodos definidos em sua superclasse. Com isso, é possível reaproveitar o comportamento existente, adicionar novos membros ou sobrescrever (override) métodos para especializar o funcionamento da nova classe.

    Classe Principal (Pessoa):
        -> super class, base class, parent class
    Classes filhas (Cliente):
        -> sub class, child class, derived class
    
    O INICIALIZADOR E O PAPEL DO super()

        Quando uma subclasse redefine o método __init__, ela sobrescreve a inicialização padrão. Para garantir que o estado interno definido na superclasse seja devidamente configurado, é necessário invocar o inicializador da classe pai dentro do __init__ da subclasse.

        TODA VEZ QUE CHAMA super()
            - super(NomeDaSubClasse, self) --> é como se tivesse esses parametros escondidos. Fala quem é a classe e quem é o objeto.
        
        A forma idiomática e segura de realizar essa chamada em Python é através da função embutida super() :
            - Chamada Explicíta por Nome (Conta.__init__(self, ...)):
                Funciona em hierarquias simples, mas gera problemas graves e chamadas duplicadas em estrutura de herança múltipla.
            - Chamada via super().__init__(...):
                O Python calcula dinamicamente a próxima classe a ser executada na cadeia de herança, garantindo um encadeamento cooperatio e prevenindo que construtores ancestrais sejam executados repetidamente.

    MÉTODO RESOLUTION ORDER (MRO):
        - Retorna a ordem de resolução da execução.
        - SINTAXE:
            object.mro()
    
    ARMADILHAS NA SUBCLASSIFICAÇÃO DE TIPOS EMBUTIDOS (Built-ins -> toda classe herda automaticamente de Object, uma classe que já vem no Python. Essas classes são chamadas de built-ins)

        En CPython, tentar criar subclasses diretas a partir de tipos nativos implementados em C (como dict, list ou str) apresenta um comportamento problemático: os métodos nativos da superclasse em C frequentemente ignoram os métodos sobrescritos na subclasse.

        Por exemplo, ao criar uma subclasse dict que sobrescreve __setitem__:
            class DoppelDict(dict):
                def __setitem__(self, key, value):
                    super().__setitem__(key, [value]*2)

            dd = DoppelDict(one=1)      # __init__ ignora o __setitem__ sobrescrito! --> {'one': 1}
            dd['two'] = 2              # Operador [] aciona o __setitem__ --> {'two': [2, 2]}
            dd.update(three=3)          # O método update() do dict ignora o __setitem__ --> {'three': 3}

        A Solução Idiomática:   
            - Se for necessário personalizar o comportamento de dicionários, listas ou strings, deve-se herdar das classes invólucro(wrappers) disponibilizadas no módulo collections : UserDict, UserList ou UserString. Essas classes foram projetadas em Python puro para delegar corretamente as chamadas aos métodos sobrescritos.

    BOAS PRÁTICAS DE HERANÇA E COMPOSIÇÃO EM PYTHON
        Para evitar hierarquias complexas e manter o código flexível, siga estas diretrizes de design orientado a objetos:

            1. Diferencie herança de interface e de implementação:
                Use ABCs (Abstract Base Classes) para definir contratos claros (relação "é-um").
                Para reaproveitamento de código e comportamentos específicos, prefira Mixins ou composição.

            2. Herde de no máximo uma classe concreta:
                Uma classe concreta deve ter apenas uma superclasse concreta principal.
                Todas as demais superclasses na herança múltipla devem ser ABCs ou Mixins.

            3. Ofereça classes agregadas:
                Se uma mesma combinação de Mixins e superclasses for usada com frequência pelo sistema, crie uma classe concreta vazia que reúna todas elas para simplificar a reutilização.

            4. Favoreça a composição em vez da herança:
                Subclassificar cria um acoplamento rígido.
                Manter uma referência para outro objeto e delegar tarefas a ele (composição) produz um software mais flexível, testável e fácil de manter do que cadeias longas de herança.
"""
########### Exemplo 1 #############
class Pessoa:
    def __init__(self, nome, sobrenome):
        self.nome = nome
        self.sobrenome = sobrenome

    def falar_nome_class(self):
        print(self.nome, self.sobrenome, self.__class__.__name__)

class Cliente(Pessoa): #coloca em parametro a superclasse
    ...

class Aluno(Pessoa):
    ...

c1 = Cliente('Rafael', 'Alves')
c1.falar_nome_class()
a1 = Aluno('Mikael', 'Costa')
a1.falar_nome_class()

print()
########### Exemplo 2 - OVERRIDE #############
class MinhaString(str):
    def upper(self):
        print('CHAMOU UPPER')
        return super().upper() #retornou o método upper() da str.

string = MinhaString('Rafael')
print(string.upper())

print()
########### Exemplo 3 - Vários Níveis de Herança ###########
class A:
    atributo_a = 'valor a'

    def __init__(self, atributo):
        self.atributo = atributo

    def metodo(self):
        print('A')


class B(A):
    atributo_b = 'valor b'

    def __init__(self, atributo, outra_coisa):
        super().__init__(atributo)
        self.outra_coisa = outra_coisa
        #AQUI TEM atributo_a e atributo_b .

    def metodo(self):
        print('B')


class C(B):
    atributo_c = 'valor c'

    def __init__(self, *args, **kwargs):
        # print('EI, burlei o sistema.')
        super().__init__(*args, **kwargs)
        #AQUI TEM atributo_a, atributo_b e atributo_c.

    def metodo(self):
        # super().metodo()  # B
        # super(B, self).metodo()  # A
        # super(A, self).metodo()  # object -> retorna erro porque metodo() não existe na superclass Object.
        A.metodo(self)
        B.metodo(self)
        print('C')


print(f'MRO de C: {C.mro()}')
print(f'MRO de B: {B.mro()}')
# print(A.mro())
c = C('Atributo', 'Qualquer')
#print(c.atributo)
# print(c.outra_coisa)
c.metodo()
# print(c.atributo_a)
# print(c.atributo_b)
# print(c.atributo_c)
# c.metodo()

print()
########### Exemplo 4 #############
class Conta: #ESSA É A SUPERCLASSE
    def __init__(self, clientes, numero, saldo=0):
        self.saldo = saldo
        self.clientes = clientes
        self.numero = numero

    def saque(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            return True
        return False

class ContaEspecial(Conta): #ESSA É A SUBCLASSE
    def __init__(self, clientes, numero, saldo=0, limite=0):
        super().__init__(clientes, numero, saldo) #chama o construtor da superclasse.
        self.limite = limite #atributo especializado

    #SOBRESCRITA (OVERRIDE) DO MÉTODO SAQUE PARA CONSISDERAR O LIMITE.
    def saque(self, valor):
        if self.saldo + self.limite >= valor:
            self.saldo -= valor
            return True
        return False