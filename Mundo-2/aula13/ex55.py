for i in range(1,6):
    peso = float(input('Qual o seu peso: '))
    if i == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso

print(f'O maior peso informado foi {maior:.1f} kg')
print(f'O menor peso informado foi {menor:.1f} kg') 