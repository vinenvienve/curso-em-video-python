jogador = {}
gols = []

nome = input('Digite seu nome: ')
partidas = int(input('Quantas partidas você jogou: '))
for i in range(partidas):
    gol = int(input(f'Quantos gols na partida {i+1}: '))
    gols.append(gol)

total = sum(gols)
jogador['Nome'] = nome
jogador['Gols'] = gols
jogador['Total'] = total

for c,v in jogador.items():
    print(f'O campo {c} tem valor {v}')

print('='*30)
 
for i in range(len(gols)):
    print(f'Partida {i + 1} com {gols[i]} gols')