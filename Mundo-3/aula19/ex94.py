pessoa = {}
lista = list()
mulheres = []
acima = []
total = 0
soma_idade = 0
while True:
    nome = input('Digite seu nome: ')
    total += 1

    sexo = input('Digite seu sexo: [M/F]').upper()
    while sexo != 'M' and sexo != 'F':
        sexo = input('Digite seu sexo: [M/F]').upper()


    idade = int(input('Digite sua idade: '))
    somaidade += idade

    repetir = input('Deseja continuar? [S/N]').upper()
    while repetir != 'S' and repetir != 'N':
        repetir = input('Deseja continuar? [S/N]').upper()

    

    pessoa['Nome'] = nome
    pessoa['Sexo'] = sexo
    pessoa['Idade'] = idade

    lista.append(pessoa.copy())


    if pessoa['Sexo'] == 'F':
        mulheres.append(pessoa.copy())



    if repetir == 'N':
        break

media = soma_idade / total

for pessoa in lista:
    if pessoa['Idade'] > media:
        acima.append(pessoa)


print(f'Total de pessoas cadastradas: {total}')
print(f'Media do grupo {media:.2f}')
for pessoa in mulheres:
    print(f'Mulheres cadastradas: {pessoa['Nome']}')

for pessoa in acima:
    print(f'pessoas acima da media: {pessoa['Nome']} com {pessoa['Idade']}')    