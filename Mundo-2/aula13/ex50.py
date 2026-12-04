soma = 0
cont = 0
for i in range(1,7):
    seis = int(input('Digite seis numeros: '))
    if seis % 2 == 0:
        soma += seis
        cont += 1
print(soma)
print(f'Voce digitou {cont} numeros pares')