num1 = int(input('Digite um numero: '))
num2 = int(input('Digite outro numero: '))

if num1 > num2:
    print(f'O {num1} é maior q {num2}')
elif num2 > num1:
    print(f'O {num2} é maior q {num1}')
else:
    print('Os dois numeros sao iguais')