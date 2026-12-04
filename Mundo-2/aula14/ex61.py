termo = int(input('Qual o termo da PA: '))
razao = int(input('Qual a razao: '))

contador = 1

while contador <= 10:
    print(termo)
    termo += razao
    contador += 1
