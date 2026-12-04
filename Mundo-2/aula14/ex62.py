termo = int(input('Qual o termo da PA: '))
razao = int(input('Qual a razao: '))

contador = 1

mais = 10
total = 10

while mais != 0:
    while contador <= total:
        print(termo)
        termo += razao
        contador += 1

    mais = int(input('Quantos você quer adicionar? '))
    total += mais
print(f'fim com {total} termos mostrados')