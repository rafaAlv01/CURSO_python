"""
CLASSES ABSTRATAS

    Uma classe abstrata (Abstract Base Class ou ABC) é uma classe projetada ara definir uma interface formal ou contrato para um conjunto de subclasses, estabelecendo explicitamente quais métodos e propriedades essas subclasses devem implementar.

    Sobre classes abstratas:
        - ABCs são usadas como contratos para a definição de novas classes.
        - Pra ser uma classe abstrata precisa ter PELO MENOS UM método abstrato.
        - Elas podem forçar outras classes a criarem métodos concretos(que tem corpo).
        - @abstractmethod são métodos que não têm corpo.
        - As regras para classes abstratas com métodos abstratos é que elas NÃO PODEM ser instanciadas diretamente.
        - Métodos abstratos DEVEM ser implementados nas subclasses (@abstractmethod)
        - Uma classe abstrata em Python tem sua metaclasse sendo ABCMeta.
        - É possível criar @property @setter @classmethod @staticmethod e @method como abstratos, para isso use @abstraticmethod como decorador mais interno.

    CARACTERISTICAS FUNDAMENTAIS DE UMA ABC
        - Impossibilidade de Instanciação Direta:
            Uma classe abstrata não pode ser instanciada diretamente. Se você tentar instanciar uma ABC que possua métodos abstratos pendentes, ou criar uma subclasse que não tenha implementado todos esses métodos, o interpretador Python lançará uma exceção TypeError.
        - Definição de Interfaces e Contratos:
            O objetivo principal de uma ABC é servir como modelo base para garantir que diferentes implementações sigam uma mesma assinatura de métodos e comportamento esperado.

    COMO DEFINIR E USAR UMA ABC EM PYTHON
        Para criar uma classe abstrata em Python, herda-se da classe abc.ABC (do módulo nativo abc) e decoram-se os métodos obrigatórios com @abc.abstractmethod.

        - Métodos Abstratos com Corpo Concreto:
            Um método decorado com @abstractmethod não precisa ser obrigatoriamente vazio (pass). Ele pode conter uma implementação concreta que as subclasses podem invocar usando super() para reaproveitar o código.

        - Ordem de Empilhamento de Decoradores:
            Quando o @abstractmethod é combinado com outros decoradores (como @classmethod, @staticmethod, @property), ele deve ser obrigatoriamente o decorador mais interno.

    GOOSE TYPING VS DUCK TYPING
        O Python é tradicionalmente conhecido pelo DuckTyping ("se anda como pato e faz quack como pato, é um pato"), no qual uma interface é informal e baseada na simples presença dos métodos no objeto.

        As Classes Abstratas introduziram o conteiro de Goose Typing:
            - No Goose Typing, o uso de verificações explícitas de tipo como isinstance(obj, Cls) ou issubclass(Sub, cls) torna-se aceitável e flexível, desde que Cls seja uma Classe Abstrata (ABC).

            - Isso permite validar se um objeto cumpre uma determinada interface sem acoplá-lo a uma classe concreta específica.

    SUBCLASSES VIRTUAIS e __subclasshook__
        As ABCs em Python oferecem a capacidade de reconhecer classes como subclasses sem exigir herança direta na árvore de classes:
            
            1. Registro Explícito(register):
                Através do método de classe ABC.register(MinhaClasse), pode-se registrar qualquer classe como uma subclasse virtual da ABC. A classe registrada passará em checagens de isinstance e issubclass, mantendo sua lista de herança (__mro__) totalmente limpa.
            
            2. Reconhecimento Implicito(__subclasshook__):
                Algumas ABCs definem o método especial __subclasshook__ para inspecionar dinamicamente a estrutua de outras classes. Por exemplo, a ABC collections.abc.Sized reconhece automaticamente qualquer classe que possua o método __len__ como sua subclasse virtual, dispensando a necessidade de herança explícita ou registro manual.

    ABCs PRONTAS NA BIBLIOTECA PADRÃO
        O Python traz diversas ABCs prontas para uso em seus módulos internos:
            1. collection.abc :
                Fornece interfaes para contêiners e coleções, como Iterable, Container, Sized, Sequence, MutableSequence, Mapping e Set.
                    - Métodos Concretos Herdados (Mixins):
                        Ao herdar de ABCs como MutableSequence, a subclasse ganha diversos métodos utilitários prontos (como append, reverse, extend, pop, remove), necessitando apenas implementar os métodos abstratos fundamentais (__getitem__, __setitem__, __delitem__, __len__ e insert).

            2. numbers :
                A hierarquia conhecida como "Torre Numérica"
                    (Number -> Complex -> Real -> Rational -> Integral)
            
            3. io :
                Interfaces para manipulação de strams de dados e arquivos.

    USO DE ABCs EM ARQUITETURA DE SOFTWARE (DDD / Ports e Adapters)
        Em padrões de arquitetura (como o Repository Pattern em Domain-Drive Design), as ABCs desempenham um papel vital para aplicar a Inversão de Dependência (DIP):
            - A classe abstrata atua como uma porta (Port) ou interface simplificada de abstração de dados.
            - O código de domínio depende apenas da ABC abstrata, permitindo alterar entre adaptadores concretos (Adapters) para banco de dados reais (como SQLAlchemy ou Django) e repositórios falsos para testes unitários (FakeRepository) sem afetar a lógica de negócios.

    RECOMENDAÇÕES DE USO
        1. Evite criar ABCs desnecessárias: 
            A criação de novas ABCs é reocmentada prioritariamente para desenvolvedores de frameworks e bibliotecas extensíveis.
        2. Prefira reutilizar as ABCs existentes:
            No desenvolvimento de aplicações normais, a orientação de mantenedores e especialistas em Python é reaproveitar as ABCs fornecidas pela biblioteca padrão (collections.abc, numbers), evitando criar camadas de abstração complexas antes que seja realmente necessárias.
"""
from abc import ABC, abstractmethod

class Log(ABC): #pra ser abstrata precisa herdar de ABC - é uma classe que tem como metaclasse ABCMeta. 
    @abstractmethod
    def _log(self, msg): #diferente da aula anterior, _log não é implementada, porque é um método abstrato.
        ...

    def log_error(self, msg):
        return self._log(f'Error: {msg}')

    def log_success(self, msg):
        return self._log(f'Success: {msg}')


class LogPrintMixin(Log):
    def _log(self, msg): #aqui é a implementação obrigatória na subclasse.
        print(f'{msg} ({self.__class__.__name__})')


l = LogPrintMixin()
l.log_error('Oi')

############## Como definir e usar uma ABC ############
import abc

class Repositorio(abc.ABC):
    
    @abc.abstractmethod
    def adicionar(self, item):
        """Adiciona um item ao repositório."""
        pass
    
    @abc.abstractmethod
    def obter(self, item_id):
        """Recupera um item pelo seu identificador."""
        pass