"""
__repr__ e __str__

    __repr__ é a representação do objeto. -> pra desenvolvedor. passando pra outros desenvolvedores sobre como esse objeto deve ser criado.
    __str__ fala pro Python retornar a representação de string do objeto.

    1. REPRESENTAÇÃO NÃO-AMBÍGUA / DESENVOLVEDOR (__repr__)

        Objetivo:
            Retornar uma representação em string precisa e não-ambigua do objeto, voltada primariamente para desenvolvedores, depuração(debugging) e logs.
        Convenção de Design:
            A string retornada deve, sempre que possível, ser formatada como o próprio código fonte em Python necessário para recriar a instância (de modo que eval(repr(obj)) == obj). Quando essa reconstrução não for viável, é padrão retornar uma descrição textual delimitada pelos sinais < e > .
            Ex:
                f = open('file.dat')
                f
                saída: <_io.TextIOWrapper name='file.dat' mode='r' encoding='UTF-8 >
        Como é invocado:
            Pela função embutida repr(), pela exibição de valores no console interativo, por depuradores, pelo marcador %r na formatação legada e pela flag !r em f-strings ou no método .format() .

    2. REPRESENTAÇÃO AMIGÁVEL / USUÁRIO FINAL (__str__)

        Objetivo:
            Retornar uma representação amigável e de fácil leitura para apresentação ao usuário final.
        Convenção de Design:
            Foca na clareza de exibição dos dados, sem a necessidade de replicar a sintaxe do contrutor da classe.
        Como é invocado:
            Pela função embutida str(), pela função print() e pela interpolação padrão de strings em f-strings ou .format() .

    USANDO !r e !s na string:
        print(f'{p2!r}') -> retorna o __repr__ de p2.
        print(f'{p2!s}') -> retorna o __str__ de p2.

    MECANISMO DE FALLBACK
        Se for implementar apenas um dos dois métodos em uma classe, dê preferencia ao __repr__ .
        Quando o método __str__ não é explicitamente definido em uma classe, o interpretador Python utiliza automaticamente o método __repr__ como alternativa de fallback para atender as chamadas de print() e str() .
"""

class Ponto:
    def __init__(self, x, y, z='String'):
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        return f'({self.x},{self.y})'

    def __repr__(self):
        class_name = type(self).__name__
        return f'{class_name}(x={self.x}, y={self.y}, z={self.z})' #fazer dessa forma torna o código dinamico. Se alguma classe herdar de Ponto, vai saber de onde veio essa representação.

    def __add__(self, other):
        return Ponto(self.x + other.x, self.y + other.y)

    def __gt__(self, other) -> bool:
        situation_one = self.x > other.y and self.y >= other.y
        situation_two = self.x >= other.y and self.y > other.y
        return situation_one or situation_two

#tente comentar o método __str__ acima para ver o que os prints resolvem.
p1 = Ponto(1, 2)
p2 = Ponto(978, 876)
p_soma = p1 + p2
p_mais_soma = p1 + p2 + p_soma

print(p1)
print(repr(p1))
print(p2)

print()
print(f'Usando !r : {p2!r}')
print(f'Usando !s : {p2!s}')

print()
print(f'A soma entre os dois objetos: {p_soma}, do tipo: {type(p_soma)}')
print(f'A soma entre os três objetos: {p_mais_soma}, do tipo: {type(p_mais_soma)}')

print()
print(f'{p1} > {p2} ? R: {p1 > p2}')
print(f'{p2} > {p1} ? R: {p2 > p1}')

