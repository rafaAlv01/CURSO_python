# Context Manager como função - Criando e Usando gerenciadores de contexto

"""
Quando faz sentido deixar a exceção subir (sem except)
    1. Responsabilidade do chamador:
        O código que usa o with geralmente sabe o contexto de negócio e pode decidir fazer retry, registrar log de domínio ou exibir uma mensagem amigável.

    2. Limpeza garantida sem engolir o erro:
        Em um gerenciador de contexto baseado em @contextlib.contextmanager, usar try ... finally permite fechar arquivos, conexões ou restaurar sys.stdout.write na saída e ainda deixar a exceção propagar para quem chamou o bloco with.

Quando tratar no gerenciador de contexto (except ou __exit__) faz sentido
    1. Tradução ou enriquecimento de erro:
        Converter um erro de baixo nível (como OSError ou falha de rede) em uma exceção mais clara do seu domínio, ou adicionar informações úteis (como o endereço/recurso envolvido).

    2. Supressão intencional:
        Em casos específicos (como ignorar um erro esperado de limpeza ou encerramento), tratar e suprimir evita que o programa quebre por um detalhe secundário.

    3. Risco de deixar o estado inconsistente:
        Se uma exceção ocorre no meio de uma operação crítica e você não reage a ela (por exemplo, fazer rollback em uma transação), o finally sozinho pode limpar o recurso, mas deixar dados ou estado pela metade.

Tratar fora do with (responsabilidade de quem chama)
    Quando o gerenciador de contexto apenas garante a limpeza (com try ... finally ou sem suprimir no __exit__), quem usa o with envolve a chamada em try ... except:

    Ex:
        try:
            with sessao_operacao("importação") as operacao:
                print(f"Executando {operacao}")
                raise RuntimeError("Falha inesperada")
        except RuntimeError as e:
            print(f"Chamador decidiu como lidar com o erro: {e}")

Limpeza garantida + quem chama decide o erro:
    1. use try ... finally no gerenciador (sem engolir a exceção) e deixe o try ... except no código chamador.

Reação automática do recurso ao erro (ex.: rollback ou log centralizado):
    1. trate no __exit__ ou no except ao redor do yield, decidindo com return True (suprimir) ou raise (propagar).
"""

from contextlib import contextmanager
from pathlib import Path

BASE_DIR = Path.cwd()
SAVE_TO = BASE_DIR / 'arquivos_apoio' / 'contextlib_contextmanager_exemplo.txt'

@contextmanager
def my_open(caminho_arquivo, modo):
    try:
        print('Abrindo arquivo...')
        arquivo = open(caminho_arquivo, modo, encoding='utf-8')
        yield arquivo #pausa no meio do arquivo.
    except Exception as e: #O ideal é não tratar exceção com except aqui, porque o desenvolvedor que está trabalhando no contextmanager deve tratar o erro da melhor forma.
        print('Ocorreu um erro: ', e.__class__.__name__)
    finally:
        print('Fechando arquivo')
        arquivo.close()


with my_open(SAVE_TO, 'w') as file: #my_open é executado 2 vezes: no inicio (vai até o yield) e no final (depois do yield)
    print('WITH', file)
    file.write('Criando Context Manager com o decorador @contextmanager.\n')
    file.write('Acontece uma exceção aqui', 123)
    