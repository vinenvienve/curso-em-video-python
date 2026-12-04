# Dicionário que guarda os dados de um jogador
jogador = {}
# Lista principal que guarda todos os jogadores
jogadores = []
# Repete o cadastro enquanto o usuário desejar
while True:
    # Cria uma lista vazia para os gols de cada jogador
    gols = []
    # Recebe o nome do jogador
    nome = input('Digite seu nome: ')
    # Recebe a quantidade de partidas disputadas
    partidas = int(input('Quantas partidas você jogou: '))
    # Repete uma vez para cada partida
    for i in range(partidas):
        # Recebe a quantidade de gols da partida atual
        gol = int(input(f'Quantos gols na partida {i + 1}: '))
        # Adiciona os gols à lista
        gols.append(gol)
    # Soma todos os gols do jogador
    total = sum(gols)

    # Adiciona as informações ao dicionário
    jogador['Nome'] = nome
    jogador['Gols'] = gols
    jogador['Total'] = total

    # Guarda uma cópia do jogador na lista principal
    jogadores.append(jogador.copy())

    # Pergunta se deseja cadastrar outro jogador
    repetir = input('Deseja continuar? [S/N] ').upper()

    # Se responder N, encerra o cadastro
    if repetir == 'N':
        break


# Mostra o cabeçalho da tabela
print(f'{"COD":<5}{"NOME":<15}{"GOLS":<18}{"TOTAL":<5}')
print('-' * 43)

# Percorre todos os jogadores cadastrados
for i in range(len(jogadores)):

    # Mostra código, nome, lista de gols e total de cada jogador
    print(
        f'{i:<5}'
        f'{jogadores[i]["Nome"]:<15}'
        f'{str(jogadores[i]["Gols"]):<18}'
        f'{jogadores[i]["Total"]}'
    )

print('=' * 43)
# Permite consultar vários jogadores
while True:
    # Recebe o índice do jogador desejado
    consulta = int(input('Qual jogador deseja consultar? (-1 para sair): '))
    # Encerra a consulta quando o usuário digitar -1
    if consulta == -1:
        break
    # Verifica se o índice corresponde a algum jogador cadastrado
    if 0 <= consulta < len(jogadores):
        # Mostra o nome do jogador escolhido
        print(f'Jogador: {jogadores[consulta]["Nome"]}')
        # Percorre as partidas desse jogador
        for i in range(len(jogadores[consulta]['Gols'])):
            # Mostra quantos gols ele fez em cada partida
            print(
                f"Partida {i + 1} com "
                f"{jogadores[consulta]['Gols'][i]} gols"
            )
        # Mostra o total de gols desse jogador
        print(f'Total de gols: {jogadores[consulta]["Total"]}')
    else:
        # Caso o usuário informe um índice que não existe
        print('Jogador não encontrado!')    