soma = 0
maior = 0
menor = 0
nome_velho = ''
for i in range(1,5):
    nome = input('Digite seu nome: ')
    idade = int(input('Digite sua idade: '))
    sexo = input('Digite seu sexo "M para masculino" "F para feminino": ').upper()
    
    soma += idade
    media =  soma / 4

    if sexo == 'M' and idade > maior:
        maior = idade 
        nome_velho = nome 

    if sexo == 'F' and idade < 20:
        menor += 1


print(f'A media de idade do grupo é {media}')
print(f'O homem mais velho do grupo é {nome_velho} com {maior} anos')
print(f'E a quantidade de mulheres com menos de 20 anos é {menor}')