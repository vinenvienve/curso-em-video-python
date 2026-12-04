num = int(input('Digite um valor: '))
soma = 0
contador = 0
while num != 999:   
    soma += num
    contador += 1
    num = int(input('Digite um valor: '))   

print(f'Fora digitados {contador} numeros e a soma entre eles é {soma}')
