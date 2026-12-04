nota1 = float(input('Digite sua 1 nota: '))
nota2 = float(input('Digite sua 2 nota: '))
media = (nota1 + nota2) / 2
if media < 5:
    print('Reprovado')
elif media >= 5 and media < 7:
    print('Recuperação')
else:
    print('Aprovado')

