boletim = []
while True:
    nota_aluno = []
    aluno = []

    nome = input('Digite seu nome: ')
    
    nota = float(input('Digite sua nota: '))
    nota1 = float(input('Digite sua segunda nota: '))

    media = (nota + nota1) / 2

    nota_aluno.append(nota)
    nota_aluno.append(nota1)

    aluno.append(nome)
    aluno.append(media)
    aluno.append(nota_aluno)
    
    boletim.append(aluno)

    repetir = input('Deseja repetir? [S/N]').upper()
    while repetir != 'N' and repetir != 'S':
        repetir = input('Deseja repetir? [S/N]').upper()

    if repetir == 'N':
        break


for i in range(len(boletim)):
    print(f'{i} - {boletim[i][0]} - Média: {boletim[i][1]}')

while True:
    numero = int(input('Digite o número do aluno (999 para sair): '))

    if numero == 999:
        break
    if numero >= 0 and numero < len(boletim) :
        print(boletim[numero][2])
