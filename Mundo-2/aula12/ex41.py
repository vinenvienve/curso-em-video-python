idade = int(input('Qual sua idade: '))


if idade <= 9:
    print('Mirim')
elif idade <= 14:
    print('Infatil')
elif idade <= 19:
    print('Junior')
elif idade <= 20:
    print('Sênior')
else:
    print('Master')