nome = input('Digite seu nome: ')
media = float(input('Digite sua media: '))  

situaçao = {'Nome': nome, 'Media': media}

if media >= 7:
    situaçao['situação'] = 'Aprovado'
elif media >= 3:
    situaçao['situação'] = 'Recuperação'
else:
    situaçao['situação'] = 'Reprovado'

for chave,valor in situaçao.items():
    print(chave,valor)