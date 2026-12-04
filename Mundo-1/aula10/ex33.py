n1 = int(input('Digite o primeiro numero: '))
n2 = int(input('Digite o segundo numero: '))
n3 = int(input('Digite o terceiro numero: '))

maior = max(n1,n2,n3)
menor = min(n1,n2,n3)
inter = (n1 + n2 + n3) - maior - menor

print(f'O maior numero digitado é {maior}')
print(f'O menor numero digitado é {menor}')
print(f'E o intermediario é {inter}')