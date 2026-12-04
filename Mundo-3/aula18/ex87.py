matriz = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]
soma = 0
soma_terceira = 0
maior = 0
for linha in range(3):
    for coluna in range(3):
        valor = int(input(f'Digite um valor para {linha},{coluna}: '))
        matriz[linha][coluna] = valor

        if valor % 2 == 0:  
            soma += valor

for linha in range(3):
    soma_terceira += (matriz[linha][2])

maior = max(matriz[1])

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]}]', end=' ')

    print()

print(soma)
print(soma_terceira)
print(maior)