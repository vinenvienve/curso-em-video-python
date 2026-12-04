soma = 0
cont = 0
for i in range(1,501):
    if i % 2 != 0 and  i % 3 == 0:
        soma += i
        cont += 1
print(f'a soma total fica {soma}')
print(f'e tem {cont} numeros')