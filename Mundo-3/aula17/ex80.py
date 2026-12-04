lista = []
valor = 0


for i in range(1,6):
    valor = int(input('Digite 5 valores: '))

    inserir = False

    for i in range(len(lista)):
        if  valor < lista[i]:
            lista.insert(i,valor)
            inserir = True
            break
    if not inserir:
        lista.append(valor)


print(lista)    