# # teste = []
# teste.append('Gustavo')
# teste.append(40)

# galera = []
# galera.append(teste[:])
# teste[0] = 'Maria'
# teste[1] = 22 
# galera.append(teste[:]) 

# print(galera)

# galera = [['joao',19], ['ana', 12], ['marcos',23], ['joaquim', 60]]
# print(galera[3][1])

# for i in galera:
#     print(f'{i[0]} tem {i[1]} anos de idade')  



galera = []
dado = []
for c in range(0,3):
    dado.append(input('Nome: '))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()


maior = 0
menor = 0
for p in galera:
    if p[1] >= 21:
        print(f'{p[0]} Maior de idade')
        maior += 1
    else:
        print(f'{p[0]} Menores de idade')
        menor += 1

print(f'maior de idade {maior} e  menor de idade {menor}')
