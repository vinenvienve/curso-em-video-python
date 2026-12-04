notas50 = 0
notas20 = 0
notas10 = 0 
notas1 = 0

valor = int(input('Digite o valor a ser sacado: '))
while valor != 0:
    if valor >= 50:
        notas50 += 1
        valor -= 50

    elif valor >= 20:
        notas20 += 1
        valor -= 20
    elif valor >= 10:
        notas10 += 1
        valor -= 10
    else:
        notas1 += 1
        valor -= 1  


print(f'notas de 50 a sacar {notas50}')
print(f'notas de 20 a sacar {notas20}')
print(f'notas de 10 a sacar {notas10}')
print(f'notas de 1 a sacar {notas1}')

