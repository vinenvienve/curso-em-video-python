n1 = float(input('Digite o tamanho da primeira reta: '))
n2 = float(input('Digite o tamanho da segunda reta: '))
n3 = float(input('Digite o tamanho da terceira reta: '))

maior = max(n1,n2,n3)
menor = min(n1,n2,n3)
inter = (n1 + n2 + n3) - maior - menor

if menor + inter > maior:
    print('é possivel fazer um triangulo')
else:
    print('Nao é possivel fazer um triangulo')