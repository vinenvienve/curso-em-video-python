cont = 0
soma = 0
numero = int(input('Digite um numero: '))
while numero != 999:
    soma += numero
    cont += 1
    numero = int(input('Digite um numero: '))
    if numero == 999:
        break

     
print(f'foram contados {cont} numeros')
print(f'A soma entre eles foi de {soma}')
   