"""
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

    MIXINS: no exemplo abaixo, LofFileMixin é uma subclasse de Log. Ela herda de Log e sobrescreve(override) o método log. O usuário não tem acesso ao método log da classe Log, mas tem acesso ao método log da classe LogFileMixin, que herda de Log.

    Template Method: "Esse vai ser o método, essa vai ser a assinatura do método, e esse vai ser o retorno. Agora, você vai implementar o corpo dele da forma que quiser."
"""
from pathlib import Path
BASE_FILE = Path(__file__).parent.parent #mesma coisa que Path.cwd() #diretório de trabalho atual
LOG_FILE = BASE_FILE / 'arquivos_apoio' / 'aula63.txt'

class Log: #Essa é uma abstração: eu não quero que qualquer pessoa utilize essa classe diretamente.
    def _log(self, msg): #isso é um padrão de projeto chamado Template Method. Ele parece inutil, mas é muito importante.
        raise NotImplementedError('Implemente o método log')

    def log_error(self, msg): #esse método log_error é passado pras outras classes.
        return self._log(f'Error: {msg}')

    def log_success(self, msg): #esse método log_success é passado pras outras classes.
            return self._log(f'Success: {msg}')

class LogFileMixin(Log): #é um Log
    def _log(self, msg):
        msg_formatada = f'{msg} - {self.__class__.__name__}'
        with open(LOG_FILE, 'a', encoding='utf-8') as file:
            file.write(msg_formatada)
            file.write('\n')

class LogPrintMixin(Log): #é um Log
    def _log(self, msg):
        print(f'{msg} - {self.__class__.__name__}')

if __name__ == '__main__':
    #l= LogFileMixin()
    lp = LogPrintMixin()
    lp.log_error('Quero um emprego')
    lp.log_success('Tenho um emprego')
    lf = LogFileMixin()
    lf.log_error('Quero um emprego')
    lf.log_success('Tenho um emprego')

print()
############## Exemplo - Eletronico, Smartphone com Mixin ##############
class Eletronico:
    def __init__(self, name):
        self._name = name
        self._ligado = False

    def ligar(self):
        if not self._ligado:
            self._ligado = True

    def desligar(self):
        if self._ligado:
            self._ligado = False

class Smartphone(Eletronico, LogPrintMixin): #herança multipla, colocou LogPrintMixin, que não é da familia de Eletronico, que vai adicionar uma funcionalidade a mais.

    def ligar(self):
        super().ligar()
        if self._ligado:
            msg = f'{self._name} está ligado'
            self.log_success(msg)

    def desligar(self):
        super().desligar()
        if not self._ligado:
            msg = f'{self._name} está desligado'
            self.log_success(msg)

galaxy_a = Smartphone('Galaxy A')
iphone = Smartphone('Iphone')

galaxy_a.ligar()
iphone.desligar()