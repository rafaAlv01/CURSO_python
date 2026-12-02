"""
POLIMORFISMO

    Representa a capacidade de diferentes classes responderem a uma mesma mensagem ou chamada de método de maneira específicas para cada tipo.
    Isso permite que o código cliente enteraja com mulitplos objetos utilizando uma interface unificada, sem precisar saber a classe exata de cada objeto ou recorrer a blocos encadeados de if/elif checando tipos.

    Polimorfismo é o princípio que permite que classes derivadas de uma mesma superclasse tenham métodos iguais (com a mesma assinatura) mas comportamentos diferentes.

    FORMAS EM POLIMORFISMO:
        1. DuckTyping:
            Para que muitos objetos sejam tratados de forma polimórfica em Python, não é necessário que eles herdem da mesma classe. Basta que implementem os mesmos métodos ou métodos especiais com a mesma assinatura e comportamento esperado.

        2. Por Herança e Sobrescrita (Method Override):
            Quando há uma relação explícita de herança ou uso de Classes Abstratas(ABCs) via abc.ABC e @abstractmethod, as subclasses especializam o comportamento da superclasse.
            Em vez de usar isintance para tomar decisões condicionais - o que é considerado MÁ PRATICA de design -, deixa-se que o próprio interpretador Python invoque o método correto da instância (via __mro__).

        3. Com Single Dispatch (functools.singledispatch)
            Diferente de linguagens como Java e C++, o Python não suporta sobrecarga tradicional de métodos (ter multiplos métodos com o mesmo nome na mesma classe variando apenas os tipos dos argumentos no mesmo escopo).
            Para resolver essa necessidade sem encher uma função de verificações condicionais de tipo, o Python disponibiliza o decorador @singledispatch no módulo functools. Ele cria funções genéricas que escolhem a implementação adequada com base no tipo do primeiro argumento.

            Isso permite estender o comportamento do sistema de forma modular para novos tipos sem alterar a função base.

    ASSINATURA DO MÉTODO:
        nome, parâmetros e retorno iguais.
        SO"L"ID
            S -> Single Responsability Principle
            O -> Open-Closed Principle
            L -> Liskov Substitution Principle
            I -> Interface Segregation Principle
            D -> Dependency Inversion Principle

    PRINCIPIO DA SUBSTITUIÇÃO DE LISKOV
        Objetos de uma superclasse devem ser substituíveis por objetos de uma subclasse sem quebrar a aplicação.
        Onde você usar uma superclasse, qualquer subclasse dessa classe, deve substituir a superclasse. 
"""
from abc import ABC, abstractmethod

class Notificacao(ABC):
    def __init__(self, mensagem) -> None:
        self.mensagem = mensagem

    @abstractmethod
    def enviar(self) -> bool:
        ...

class NotificacaoEmail(Notificacao):
    def enviar(self) -> bool:
        print('E-mail: enviando - ', self.mensagem)

class NotificacaoSMS(Notificacao):
    def enviar(self) -> bool:
        print('SMS: enviando - ', self.mensagem)

def notificar(notificacao: Notificacao): #esse objeto notificacao muda o objeto sem quebrar a aplicação!
    notificacao_enviada = notificacao.enviar()

    if notificacao_enviada:
        print('Notificacao Enviada')
    else:
        print('Notificacao NAO Enviada')

notificacao_email = NotificacaoEmail('testando e-mail')
notificacao_sms = NotificacaoSMS('testando SMS')

notificar(notificacao_email) #o código usou uma notificação do tipo email e sms de forma POLIMÓRFICA! Isso é polimorfismo.
notificar(notificacao_sms)

print()
########## Exemplo Duck Typing #############
class ProcessadorPDF:
    def exportar(self, dados):
        return f"Gerando PDF com: {dados}"


class ProcessadorCSV:
    def exportar(self, dados):
        return f"Gerando CSV com: {dados}"


# Função cliente polimórfica: aceita qualquer objeto com o método .exportar()
def gerar_relatorio(processador, dados):
    print(processador.exportar(dados))


# Diferentes objetos executados pela mesma interface:
gerar_relatorio(ProcessadorPDF(), "Relatório de Vendas")
gerar_relatorio(ProcessadorCSV(), "Relatório de Vendas")

print()
###################### Exemplo Herança - Override ##########################
import abc

class Notificador(abc.ABC):
    @abc.abstractmethod
    def enviar(self, mensagem):
        pass

class NotificadorEmail(Notificador):
    def enviar(self, mensagem):
        print(f"Enviando E-mail: {mensagem}")

class NotificadorSMS(Notificador):
    def enviar(self, mensagem):
        print(f"Enviando SMS: {mensagem}")

# O código cliente trata todos como a abstração 'Notificador'
notificadores: list[Notificador] = [NotificadorEmail(), NotificadorSMS()] #quando faz notificadores: list[Notificador], ta dizendo ao interpretador que notificadores é uma variável do tipo lista de Notificador.

for n in notificadores:
    n.enviar("Sua conta foi atualizada!") #aqui, n pode mudar de acordo com o objeto. O código não quebra pq os dois objetos possuem o método enviar()

print()
##################################### Exemplo dispatch ######################
from functools import singledispatch
import html


@singledispatch
def htmlize(obj):
    content = html.escape(repr(obj))
    return f"<pre>{content}</pre>"


@htmlize.register(str)
def _(text):
    content = html.escape(text).replace("\n", "<br />\n")
    return f"<p>{content}</p>"


@htmlize.register(int)
def _(n):
    return f"<pre>{n} (0x{n:x})</pre>"


# Chamadas polimórficas direcionadas pelo tipo do dado:
print(htmlize("Linha 1\nLinha 2"))  # Usa a versão para 'str'
print(htmlize(42))                  # Usa a versão para 'int'