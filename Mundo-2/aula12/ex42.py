lado1 = float(input('Digite uma reta: '))
lado2 = float(input('Digite outra reta: '))
lado3 = float(input('Digite a ultima reta: '))

maior = max(lado1,lado2,lado3)
menor = min(lado1,lado2,lado3)
inter = (lado1 + lado2 + lado3) - maior - menor

if menor + inter > maior:
    print('É possivel fazer um triangulo')
    if lado1 == lado2 and lado1 == lado3:
        print('É um triangulo Equilatero')
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print('É um triangulo isósceles')
    else:
        print('É um triangulo Escaleno')
else:
    print('Não é possivel fazer um triangulo')