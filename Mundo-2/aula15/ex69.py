pessoas = 0
mulheres = 0
homem = 0 
repetir = 'S'
while repetir == 'S':
    nome = input('Digite seu nome: ')
    idade = int(input('Digite sua idade: '))
    sexo = input('Digite seu sexo "M para masculino" "F para feminino": ').upper()
    while sexo != 'M' and sexo != 'F':
        sexo = input('Digite seu sexo "M para masculino" "F para feminino": ').upper()


    
    if sexo == 'M':
        homem += 1

    if idade > 18:
        pessoas += 1

    if sexo == 'F' and idade < 20:
        mulheres += 1
    repetir = input('Quer cadastrar mais uma pessoa? [S/N]').upper()
    while repetir != 'S' and repetir != 'N':
        repetir = input('Quer cadastrar mais uma pessoa? [S/N]').upper()
    if repetir == 'N':
        break


print(f'Foram registradas {pessoas} pessoas com mais de 18 anos')
print(f'Foram registrados {homem} homens')
print(f'E foram registradas {mulheres} mulheres com menos de 20 anos')