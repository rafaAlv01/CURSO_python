"""
    A função extend funciona como um for que usa append para inserir coisas na lista. A diferença é que vc passa a lista inteira pra inserção.

"""

#ex:

class Carrinho:
    def __init__(self):
        self._produtos = []

    def inserir_produtos(self, *produtos):
        self._produtos.extend(produtos)

    def listar_produtos(self):
        print()
        for produto in self._produtos:
            print(produto)
        print()

car1 = Carrinho()

car1.inserir_produtos('arroz', 'carne', 'suco', 'leite', 'nescau', 'produtos de higiene')

car1.listar_produtos()