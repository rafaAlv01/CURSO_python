# Método especial __call__

# callable é algo que pode ser executado com parênteses

# Em classes normais, __call__ faz a instância de uma classe "callable".

# Sem o call, ao fazer call1 = CallMe('82197983712') e logo em seguida call1(), vai gerar um TypeError, pois call1() não é callable (executável).

class CallMe:
    def __init__(self, phone):
        self.phone = phone

    def __call__(self, nome):
        print(nome, 'está chamando', self.phone)
        return 2134


call1 = CallMe('23945876545')
retorno = call1('Rafael Alves')
print(f'Retorno : {retorno}')