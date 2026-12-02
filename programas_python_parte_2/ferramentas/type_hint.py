"""
ANOTAÇÃO DE TIPO (type hint)

    Em Python, os dois pontos (:) representam uma anotação de tipo (type hint).

    No trecho notificadores: list[Notificador], a sintaxe lê-se da seguinte forma:
        1. notificadores -> o nome da variável ou parâmetro.

        2. : -> indica que o que vem a seguir é a tipagem esperada.

        3. list[Notificador] -> informa que a variável deve ser uma lista (list) contendo objetos da classe/tipo Notificador.

    O que isso faz na prática?
        1. Não altera a execução:
            O interpretador do Python ignora essa marcação em tempo de execução. Se você passar uma lista de inteiros ou uma string para notificadores, o Python não vai gerar um erro por causa dos dois pontos.

        2. Melhora o autocomplete da IDE:
            Editores como o VS Code usam essa informação para sugerir os métodos e atributos da classe Notificador quando você iterar sobre a lista (por exemplo, for n in notificadores: n.enviar()).

        3. Permite análise estática:
            Ferramentas de checagem de tipos (como mypy ou Pyright) leem essa anotação para avisar caso você tente passar um tipo incompatível antes mesmo de rodar o código.

        4. Documenta o código:
            Deixa explícito para quem lê o que aquela variável armazena, sem depender de comentários extras.
"""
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
notificadores: list[Notificador] = [NotificadorEmail(), NotificadorSMS()] #quando faz "notificadores: list[Notificador]", ta dizendo ao interpretador que notificadores pode ser uma variável do tipo lista, contendo objetos do tipo Notificador.

for n in notificadores:
    n.enviar("Sua conta foi atualizada!") #aqui, n pode mudar de acordo com o objeto. O código não quebra pq os dois objetos possuem o método enviar()

print()