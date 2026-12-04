# num = [2,9,4,6]
# num[2] = 3
# num.append(7)
# num.sort(reverse=True)
# num.insert(1,1)
# if 9 in num:
#     num.remove(9)
# else:
#     print('n tem esse numero')
# print(num)

# print(f'essa lista tem {len(num)} numeros')

valores = []

for cont in range(1,5):
    valores.append(int(input('Digite um valor: ')))


for c, i in enumerate(valores):
    print(f'na posiçao {c} encontrei o valor {i}')