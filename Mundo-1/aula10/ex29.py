vel = int(input('Qual a sua velocidade: '))
if vel > 80:
    excesso = vel - 80
    multa = excesso * 7
    print('multado')
    print(f'O valor da multa saira {multa}')
else:
    print('nao multado')
