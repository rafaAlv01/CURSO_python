"""
Relações entre Classes: Associação, Agregação e Composição.

    Em POO, dificilmente objetos trabalham de forma isolada. Eles colaboram entre si para modelar o domínio e realizar tarefas. As três formas fundamentais de relacionamento estrutural do tipo "tem-um" ou "usa-um" são a Associação, a Agregação e a Composição.

    Associação (Usa-um / Conhece-um) -> um para um
        - Relacionamento mais geral e de menor aoplamento entre duas classes independentes. Ela indica apenas que um objeto conhece ou utiliza outro.
        - Ocorre quando uma classe usa outra classe pra realizar determinada ação.
        - SÃO INDEPENDENTES, a destruição de um objeto não causa nenhum impacto no outro.

    Agregação (Tem um --- Todo-Parte Fraco) -> um para muitos
        - Forma especializada de associação que representa uma relação "todo-parte" fraca. A classe agregadora(o todo) agrupa uma coleção ou conjunto de instâncias de outra classe (as "partes"), mas essas partes possuem vida própria fora do objeto agregador.
        - SÃO INDEPENDENTES, se a classe principal for destruída, os objetos contidos continuam existindo na RAM.
    
    Composição (Tem um --- Todo-Parte Forte) -> um para muitos
        - Na composição, a classe contêiner (o "todo") é responsável direta por instanciar, gerenciar e controlar o ciclo de vida das suas partes constitutivas. A parte não existe independentemente fora do contexto do todo.
        - SÃO DEPENDENTES, o ciclo de vida é estritamente atrelado à classe contêiner. Quando o objeto pai for destruído ou coletado pelo garbage collector, todas as suas partes compostas internas são destrídas junto com ele.

    NOTA:
        - Na orientação a objetos moderna, a composição é a base de um dos princípios de design mais importantes do Gang of Four(GoF): "Favoreça a composição de objetos em relação à herança de classes".
        - Enquanto a herança gera um acoplamento rígido de tipos (onde mudanças na superclasse podem quebrar acidentamente as subclasses), a composição permite construir comportamentos complexos combinando pequenos objetos flexíveis e fáceis de testar em tempo de execução.
"""

########### ASSOCIAÇÃO ##############
class Escritor:
    def __init__(self, name):
        self.name = name
        self.ferramenta = None #UM ATRIBUTO QUE REFERENCIA UMA FERRAMENTA DE ESCREVER.

    @property
    def ferramenta(self):
        return self._ferramenta

    @ferramenta.setter
    def ferramenta(self, ferramenta):
        self._ferramenta = ferramenta

class FerramentaDeEscrever:
    def __init__(self, name):
        self.name = name

    def escrever(self):
        return f'{self.name} está escrevendo.'

escritor = Escritor('Rafael')
notebook = FerramentaDeEscrever('Notebook Gamer')
tablet = FerramentaDeEscrever('Tablet')

escritor.ferramenta = notebook

print(f'Por ser uma associação muito simples, é possível usar a variavel notebook sozinho: {notebook.escrever()}')
print(f'Usando pelo escritor: {escritor.ferramenta.escrever()}')

escritor.ferramenta = tablet
print(f'Escritor mudou de ferramenta: {escritor.ferramenta.escrever()}')

print()
################### AGREGAÇÃO ####################
class Carrinho:            #Um carinho de compras agrega um ou mais produtos.
    def __init__(self):
        self._produtos = []

    def total(self):
        return sum([p.preco for p in self._produtos])

    def inserir_produtos(self, *produtos):
        self._produtos.extend(produtos)

    def listar_produtos(self):
        print()
        for produto in self._produtos:
            print(produto.name, produto.preco)
        print()

class Produto:
    def __init__(self, name, preco):
        self.name = name
        self.preco = preco

car1 = Carrinho()
p1, p2 = Produto('Notebook Gamer', 8000), Produto('Tablet', 2500)
car1.inserir_produtos(p1, p2)
car1.listar_produtos()

############### COMPOSIÇÃO ##################

class Cliente:
    def __init__(self, name):
        self.name = name
        self.enderecos = []

    def inserir_endereco(self, rua, numero):
        self.enderecos.append(Endereco(rua, numero)) #criando o objeto Endereco atrelado ao objeto cliente1

    def inserir_endereco_externo(self, endereco):
        self.enderecos.append(endereco)

    def listar_enderecos(self):
        for endereco in self.enderecos:
            print(endereco.rua, endereco.numero)

    def __del__(self): #finalizador. Quando a classe está prestes a ser eliminado da memória, esse método é chamado.
        print('APAGANDO OBJETO CLIENTE')
        ...            

class Endereco:
    def __init__(self, rua, numero):
        self.rua = rua
        self.numero = numero

    def __del__(self): #finalizador. Quando o objeto está prestes a ser eliminado da memória, esse método é chamado. Aqui, nota-se que os objetos Enderecos são deletados posteriormente após a finalização do programa.
        print('APAGANDO ENDERECO: ', self.rua, self.numero)
        ...

cliente1 = Cliente('Rafael')
cliente1.inserir_endereco('Teresina', 706)
cliente1.inserir_endereco('São Lourenço', 'S/N')

endereco_externo = Endereco('Bahia', 1010)
cliente1.inserir_endereco_externo(endereco_externo) #NOTA-SE QUE, QUANDO cliente1 é DELETADO(linha 124), o endereco_externo é recolhido pelo coletor de lixo do Python somente após a finalização do programa, e não junto com a destruição da classe. Ele só perde a referencia ao objeto, mas existe sem ele. Esse é um caso de Agregação.

cliente1.listar_enderecos()

del cliente1 #USANDO ESSE COMANDO, todos os objetos Enderecos são destruídos junto com a classe MARIA.

print(' \n#################################  FINAL DO PROGRAMA  ################################\n')