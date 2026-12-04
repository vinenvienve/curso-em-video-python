numero = int(input('Digite um numero: '))
fatorial = 1
contador = numero 
while contador >= 1:
    fatorial *= contador
    contador -= 1
print(f'A fatorial de {numero} é {fatorial}')

