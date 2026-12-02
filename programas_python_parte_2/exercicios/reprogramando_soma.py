"""
faça um programa que reprograma a soma.

Leão + Leoa = Filhote
"""

class string(str):
    def __init__(self, string):
        super().__init__()
        self.string = string

    def __repr__(self):
        return super().__repr__()

    def __str__(self):
        return super().__str__()

    def __add__(self, value):
        situation_one = self.string == 'Leão' and value.string == 'Leoa'
        situation_two = self.string == 'Leoa' and value.string == 'Leão'
        if situation_one or situation_two:
            return 'Filhote'
        return 'Não deu filhote'

a = string('HIPOPOTAMO')
b = string('Leoa')

c = a + b
print(c)