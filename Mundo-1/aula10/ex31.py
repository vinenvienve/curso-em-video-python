viagem = float(input('Qual a distancia da sua viagem: '))
if viagem <= 200:
    valor = 0.50 * viagem
    print(f'O valor da sua passagem fica {valor}')
else:
    valor = 0.45 * viagem
    print(f'O valor da sua passagem fica {valor}')