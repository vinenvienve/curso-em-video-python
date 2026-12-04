expresao = input('Digite uma expressao: ')

lista = []
valida = True

for i in expresao:
    if i == '(':
        lista.append(i)
    elif i == ')':
        if lista:
            lista.pop()
        else:
            valida = False
            break

if valida and not lista:
        print('Expressao valida!')
else:
        print('Expressao invalida')