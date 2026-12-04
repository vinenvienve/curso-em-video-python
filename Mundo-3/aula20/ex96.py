largura = float(input('Qual a largura do terreno: '))
comprimento = float(input('Qual o comprimento do terreno: '))

def area(largura,comprimento):
    s = largura * comprimento
    print(f'A area do terreno é {s:.2f}')

area(largura,comprimento)