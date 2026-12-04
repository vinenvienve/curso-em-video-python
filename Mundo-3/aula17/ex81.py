lista = []
repetir = 'S'
total = 0
while repetir == 'S':
    valor = int(input('Digite um valor: '))
    lista.append(valor)
    total += 1
    repetir = input('Deseja continuar? [S/N]').upper().strip()

if 5 in lista:
    print('O numero 5 esta na lista')
else:
    print('O numero 5 nao esta na lista')
print(f'total de numeros: {total}')
print(sorted(lista, reverse=True))       