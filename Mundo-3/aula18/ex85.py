lista_impar = []
lista_par = []
lista = []

for i in range(7):
    valor = int(input(f'Digite o {i+1} valor: '))
    if valor % 2 == 0:
        lista_par.append(valor)
    else:
        lista_impar.append(valor)

lista.append(lista_par)
lista.append(lista_impar)

lista_impar.sort()
lista_par.sort()
print(f'Lista dos numeros pares: {lista[0]}')
print(f'Lista dos numeros impares: {lista[1]}')

