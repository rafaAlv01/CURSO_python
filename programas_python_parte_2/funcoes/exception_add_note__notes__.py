"""
Método add.note() e o atributo __notes__

    Foram introduzidos no Python 3.11 (por meio do PEP 678) para permitir o enriquecimento contextual de exceções sem alterar a mensagem original do erro e sem a necessidade de criar novas exceções encadeadas.

    O QUE É E QUAL O OBJETIVO
        Quando uma exceção é capturada durante a execução de um programa, muitas vezes o código que a capturou possui informações adicionais de contexto (como o ID de um usuário, o nome de um arquivo sendo processado em um laço ou o número de uma iteração) que não estavam disponíveis no ponto exato onde o erro foi lançado.

        Antes do Python 3.11, para adicionar essas informações adicionais, os desenvolvedores precisavam:
            1. Modificar diretamente a mensagem da exceção alterando e.args (o que podia quebrar códigos que dependiam da mensagem EXATA).
            2. Capturar a exceção e lançar uma nova exceção encadeada usando raise NovaExcecao(...) from e (o que alterava o tipo do erro e gerava tracebacks mais longos).

        O método add_note() resolve isso permitindo anexar notas explicativas diramente no objeto da exceção existente.

    COMO FUNCIONA O MÉTODO add_note()

        O método add_note(text) é definido na classe base BaseException, o que significa que todas as exceções nativas e personalizadas do Python possuem esse método.
        
        1. ASSINATURA: excecao.add_note(nota: str)
        2. FUNCIONAMENTO: Ao ser chamado, ele recebe uma string e a insere na lista armazenada no atributo __notes__.
        3. ACÚMULO: Ele pode ser chamado múltiplas vezes na mesma exceção para adicionar várias notas em diferentes etapas da propagação do erro.

    O ATRIBUTO __notes__

        O atributo __notes__ é uma lista de strings (list[str]) associada à instancia da exceção.
            1. Criação sob demanda: O atributo __notes__ só é criado na exceção na primeira vez que o método add_note() é executado.
            2. Acesso programático: É possível inspecionar as notas diretamente no código antes de tratar ou registrar a exceção em log.

    EXIBIÇÃO NO TRACEBACK

        Quando uma exceção contendo notas não é capturada(ou é impressa via traceback.print_exc() ), o formatador padrão do Python exibe todas as notas armazenadas no __notes__ logo abaixo da mensagem principal de erro.

    PRINCIPAIS CASOS DE USO
        1. Processamento em Lotes (Batch Processing):
            Dentro de um laço for que processa centenas de itens, ao capturar uma exceção genérica, você pode enexar qual item ou linha causou a falha antes de re-lançar a exceção.
        2. Integração com ExeptionGroup e except* :
            No Python 3.11+, quando múltiplas exceções ocorrem simultaneamente em tarefas assíncronas (asyncio), elas são agrupadas em um ExceptionGroup . O add_note() é amplamente utilizado para anotar cada exceção individual dentro do grupo com o nome da tarefa que falhou.
        3. Frameworks de Teste e Logging (ex: pytest) :
            Ferramentas de teste e registradores de log utilizam add_note() para adicionar informações sobre o estado das fixtures ou variáveis locais sem mascarar o tipo do erro original.
"""

try:
    resultado = 10 / 0
except (ZeroDivisionError, ValueError) as e:
    e.add_note("Erro ocorrido no cálculo do relatório financeiro.")
    e.add_note("Contexto: Cliente ID 8492, Período: Q3.")
    raise

#usando __notes__ -> para executar esse try, comente o raise do código acima.
try:
    texto = 'abc'
    numero = int(texto)
except ValueError as e:
    e.add_note("Nota de auditoria")
    e.add_note("Programador Rafael explicando __notes__")
    print(e.__notes__) # Saída: ['Nota de auditoria']