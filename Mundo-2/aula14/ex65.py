num = int(input('Digite um valor: '))
cont = 1
total = num
maior = num
menor = num
pergunta = input('Quer continuar: [S/N]').upper()

while pergunta != 'N':
    num = int(input('Digite um valor: '))
    cont += 1
    total += num

    if num > maior:
        maior = num
    if num < menor:
        menor = num
    pergunta = input('Quer continuar: [S/N]').upper()

        
media = total / cont
print(f'A media total dos valores fica {media:.2f}')
print(f'O maior numero mostrado foi {maior} e o menor foi {menor}') 