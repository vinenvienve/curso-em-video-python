matriz = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

for linha in range(3):
    for coluna in range(3):
        valor = int(input(f'Digite um valor para [{linha},{coluna}]: '))
        matriz[linha][coluna] = valor

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]}]', end=' ')

    print()