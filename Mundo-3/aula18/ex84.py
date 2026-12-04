lista = []
lista_leve = []
lista_pesado = []
pessoa = []
total = 0

while True:
    pessoa = []

    nome = input('Digite seu nome: ')
    peso = float(input('Digite seu peso: '))

    pessoa.append(nome)
    pessoa.append(peso)

    lista.append(pessoa)

    
    total += 1

    repetir = input('Deseja continuar? [S/N]').upper()
    if repetir == 'N':
        break

maior = lista[0][1]
menor = lista[0][1]


for pessoa in lista:
    if pessoa[1] > maior:
        maior = pessoa[1]

    if pessoa[1] < menor:
        menor = pessoa[1]

for pessoa in lista:
    if pessoa[1] == maior:
        lista_pesado.append(pessoa)
    if pessoa[1] == menor:
        lista_leve.append(pessoa)


print(f'Total de pessoas cadastradas: {total}')

for pessoa in lista_pesado:
    print(f' maior pessoa: {pessoa[0]} - {pessoa[1]} kg')


for pessoa in lista_leve:
    print(f' menor pessoa: {pessoa[0]} - {pessoa[1]} kg')


