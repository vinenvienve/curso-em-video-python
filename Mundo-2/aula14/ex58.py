from random import randint
n = randint(0,10)
cont = 1
u = int(input('Tente acertar o numero: '))
while u != n:
        u = int(input('Tente novamente '))
        cont += 1
print(f'Acertou levando {cont} tentativas')
