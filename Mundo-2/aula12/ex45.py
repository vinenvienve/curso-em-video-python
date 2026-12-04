import random
numero = random.randint(1,3)
escolha = int(input('1 para pedra, 2 para tesoura e 3 para papel: '))

if numero == escolha:
    print('Empate')
elif numero == 1 and escolha == 2:
    print(f'O computador ganhou! pedra vence tesoura ')
elif numero == 2 and escolha == 3 :
    print(f'O computador ganhou! tesoura vence papel')
elif numero == 3 and escolha == 1:
    print(f'O computador ganhou! papel vence pedra')

elif escolha == 1 and numero == 2:
    print(f'O usuario ganhou! pedra vence tesoura')
elif escolha == 2 and numero == 3:
    print(f'O usuario ganhou! tesoura vence papel')
elif escolha == 3 and numero == 1:
    print(f'O usuario ganhou! papel vence pedra')
else:
    print('Numero errado')