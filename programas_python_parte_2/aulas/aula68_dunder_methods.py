"""
Python Special Methods, Magic Methods ou Dunder Methods. -> sinonimos.

    Dunder = Double Underscore(__) = __dunder__

    São coisas que já existem na linguagem.
    São importantes para o Python porque todas as operações feitas em Python passam para um Dunder Method.

    Quando faz:
        1 + 1
    Chama o Dunder Method __add__ .

    Quando for utilizar um Dunder Mathod é necessário saber os parametros do método.

    Artigo e útil:
        https://rszalski.github.io/magicmethods/
        https://docs.python.org/3/reference/datamodel.html#specialnames

    __lt__(self,other) - self < other
    __le__(self,other) - self <= other
    __gt__(self,other) - self > other
    __ge__(self,other) - self >= other
    __eq__(self,other) - self == other
    __ne__(self,other) - self != other
    __add__(self,other) - self + other
    __sub__(self,other) - self - other
    __mul__(self,other) - self * other
    __truediv__(self,other) - self / other
    __neg__(self) - -self
    __str__(self) - str
    __repr__(self) - str

"""