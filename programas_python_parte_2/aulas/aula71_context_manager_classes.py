"""
CONTEXT MANAGER COM CLASSES

    Um Context Manager em Python é um objeto projetado para controlar a execução de um cloco na instrução with. Seu objetivo principal é simplificar o padrão try/finally, garantindo a alocalão e a liberação automática de recursos (como fechar arquivos, encerrar conexões de rede, liberar travas de memória ou gerenciar transações) de for forma segura.

    1. PROTOCOLO DO CONTEXT MANAGER
        Para criar um context manager utilizando uma classe, essa classe precisa implementar dois dunder methods do modelo de dados do Python: __enter__() e __exit__() .

        __enter__(self):
            - É executado automaticamente ao entrar no bloco with.
            - Prepara o recurso e retorna o objeto que será atribuído à variável declarada na cláusula as (se utilizada).
            
        __exit__(self, exc_type, exc_val, exc_tb):
            - É executado automaticamente ao sair do bloco with, garantindo a limpeza do recurso (teardown) mesmo se ocorrer uma exceção durante a execução do bloco.
            - Recebe três argumentos obrigatórios com informações sobre exceções pendentes:
                exc_type -> o tipo de exceção
                exc_val -> a instância da exceção
                exc_tb -> o objeto de traceback
            - Se nenhuma exceção for lançada dentro do bloco, esses três argumentos recebem None.
            - TRATAMENTO DE EXCEÇÕES:
                Se o método __exit__ retornar True, a exceção é suprimida e a execução continua normalmente após o bloco with. Se retornar None ou False, qualquer exceção gerada será propagada.

    NOTA:
        - Na maioria dos casos, o ideal é o gerenciador de contexto apenas garantir a limpeza do recurso (com try ... finally ou retornando False/None no __exit__) e deixar a exceção propagar para quem chamou o with decidir como lidar com ela.
        - Essa abordagem separa responsabilidades:
            O gerenciador sabe como abrir e fechar o recurso com segurança, enquanto o código que usa o with sabe o que fazer no contexto da aplicação (tentar novamente, abortar a operação, registrar um erro de negócio ou mostrar uma mensagem ao usuário).

        Quando fugir dessa regra e tratar dentro do gerenciador?
            Existem apenas três cenários em que vale interceptar a exceção dentro do próprio gerenciador de contexto:

                1. Rollback ou limpeza condicional:
                    Quando o recurso precisa desfazer algo antes de fechar (por exemplo, dar rollback() em uma transação de banco de dados se houver erro, e commit() se não houver) — mesmo assim, depois do rollback(), o comum é dar raise para o erro continuar subindo.

                2. Tradução de erro:
                    Quando o gerenciador encapsula uma biblioteca externa ou operação de baixo nível e converte erros técnicos em exceções mais claras do seu domínio (raise ErroDeConexao(...) from erro).

                3. Supressão explícita e esperada:
                    Quando o próprio propósito do gerenciador é ignorar um erro específico - exatamente como faz o contextlib.suppress(FileNotFoundError) da biblioteca padrão do Python.

    2. CASOS DE USO
        Gerenciamento de Redes e Sockets:
            Abertura e fechamento sob demanda.
        Padrão Unit of Work (UoW):
            Usado em arquiteturas de software para controlar transações de banco de dados e garantir commits ou rollbacks atômicos.
        Manipulação de Arquivos e Temporários:
            Garantia de fechamento de descritores de arquivos.
        Locks e Semáforos em Multithreading:
            Garantia de liberação de travas para evitar deadlocks.

    3. CLASSE VS @contextmanager
        Enquanto classes oferecem uma solução completa orientada a objetos para gerenciar estados internos complexos, o módulo contextlib da biblioteca padrão fornece o decorador @contextmanager, que permite transformar uma função geradora contendo o comando yield em um gerenciador de contexto simplificado.
            Ex:
                import contextlib
                import sys

                @contextlib.contextmanager
                def looking_glass():
                    original_write = sys.stdout.write

                    def reverse_write(text):
                        original_write(text[::-1])

                    sys.stdout.write = reverse_write
                    yield "JABBERWOCKY"
                    sys.stdout.write = original_write

"""
############## EXEMPLO 1 ###############
from pathlib import Path

BASE_DIR = Path.cwd()
SAVE_TO = BASE_DIR / 'arquivos_apoio' / 'aula71.txt'
class MyOpen:
    def __init__(self, caminho_arquivo, modo):
        self.caminho_arquivo = caminho_arquivo
        self.modo = modo
        self._arquivo = None
        print('INIT')

    def __enter__(self):
        print('ENTER')
        self._arquivo = open(self.caminho_arquivo, self.modo, encoding='utf-8')
        return self._arquivo

    def __exit__(self, exc_type, exc, tb):
        print('EXIT')
        self._arquivo.close()

        #exc.add_note('Minha nota')



with MyOpen(SAVE_TO, 'w') as file:
    file.write('Criando Context Manager com classe.\n')
    #file.write('Acontece uma exceção aqui', 123)
    print('WITH', file)

print()
############## EXEMPLO 2 ###############
class ConexaoRede:
    def __init__(self, endereco):
        self.endereco = endereco
        self.conexao_aberta = False

    def __enter__(self):
        print(f"Conectando a {self.endereco}...")
        self.conexao_aberta = True
        # O valor retornado aqui é atribuído à variável do 'as'
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Encerrando conexão com {self.endereco}...")
        self.conexao_aberta = False

        # Se ocorreu um erro de valor no bloco with, tratamos e evitamos a interrupção
        if exc_type is ValueError:
            print(f"Exceção capturada e tratada no __exit__: {exc_val}")
            return True  # Retornar True suprime a exceção

    def enviar_dados(self, dados):
        if not self.conexao_aberta:
            raise RuntimeError("A conexão não está aberta!")
        print(f"Dados enviados: {dados}")


# --- Testando a classe com a instrução 'with' ---
with ConexaoRede("192.168.1.1") as conexao:
    conexao.enviar_dados("Mensagem Importante")
    # Lançando uma exceção intencional para testar o __exit__
    raise ValueError("Falha temporária de envio")

print("O programa continua executando normalmente porque o __exit__ retornou True!")