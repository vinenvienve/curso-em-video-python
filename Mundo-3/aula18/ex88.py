import random 
import time
total = int(input('Quantos jogos voce quer jogar: '))
contador = 0
jogos = []
while contador < total:
    lista = []

    while len(lista) < 6:

        mega = random.randint(1,60)

        if mega not in lista:
            lista.append(mega)
            
    lista.sort()
    jogos.append(lista)
    contador += 1


for i in range(len(jogos)):
    time.sleep(1)
    print(f'Jogo {i + 1}: {jogos[i]}')
