sal = float(input('Qual seu salario: '))

if sal <= 1250:
    novo = sal * 1.10
    print(f'Seu novo salario com o aumento de 10% {novo}')
else:
    novo = sal * 1.15
    print(f'Seu novo salario com o aumento de 15% {novo}')