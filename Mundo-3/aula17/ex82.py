lista = []
lista_par = []
lista_impar = []
repetir = 'S'
while repetir == 'S':
    valor = int(input('Digite um valor: '))
    lista.append(valor)

    if valor % 2 == 0:
        lista_par.append(valor)
    else:
        lista_impar.append(valor)
    

    repetir = input('Deseja continuar? [S/N]').upper().strip()
    while repetir != 'S' and repetir != 'N':
        repetir = input('Deseja continuar? [S/N]').upper().strip()
        if repetir == 'N':
            break

print(f'Lista par {lista_par}')
print(f'Lista impar {lista_impar}')
print(f'Lista completa {lista}')    