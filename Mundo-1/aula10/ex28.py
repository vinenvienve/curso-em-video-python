from random import randint
n = randint(0,5)

u = int(input('Tente acertar o numero: '))
if u == n:
    print('Acertou')
else:
    print(f'Tente novamente, eu pensei no {n}')