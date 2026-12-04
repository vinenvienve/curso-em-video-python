def contador(incio,fim,passo):
    if passo == 0:
        passo = 1

    if incio > fim:
        passo = -abs(passo)
    else:
        limite = fim - 1

    for i in range(incio,fim - 1,passo):
        print(i)

contador(1,11,1)
print()
contador(10, 0, 2)

inicio = int(input('Qual numero começa: '))
fim = int(input('Qual numero termina: '))
passo = int(input('Qual o passo: '))

contador(inicio,fim,passo)