termo = int(input('Qual o termo da PA: '))
razao = int(input('Qual a razao: '))
termo10 = termo + (10 * razao)
for i in range(termo,termo10,razao):
    print(i)
