lista = []
cadastro = 'S'

while cadastro == 'S':
    valor = (int(input('Digite um valor: ')))
    if valor not in lista:
        lista.append(valor)
    else:
        print('Valor duplicado n pode ser adicionado')
    cadastro = input('Quer continuar adicionando valores: ').upper()
    
print(sorted(lista))    