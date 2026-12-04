import random

jogador1 = random.randint(1,6)
jogador2 = random.randint(1,6)
jogador3 = random.randint(1,6)
jogador4 = random.randint(1,6)

jogadores = {'Jogador 1': jogador1, 'Jogador 2': jogador2, 'Jogador 3': jogador3, 'Jogador 4': jogador4}

raking = sorted(
    jogadores.items(),
    key=lambda item: item[1],
    reverse=True 
)
    
for i in range(len(raking)):
    print(f'{i + 1}° lugar: {raking[i][0]} com {raking[i][1]}')  