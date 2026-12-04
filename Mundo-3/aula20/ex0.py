# def lin():
#     print('-'*30)


# lin()
# print('Curso em video')
# lin()
# print('Aula 20')
# lin()


# def mensagem(msg):
#     print('-'*30)
#     print(msg)
#     print('-'*30)

# mensagem('aluno')

# def titulo(txt):
#     print('-'*30)
#     print(txt)
#     print('-'*30)

# titulo('Curso em video')
# titulo('Python é divertido haha')

# def soma(a,b):
#    print(f'A = {a} e B = {b}')
#    s = a + b
#    print(f'A soma A + B vale = {s}')

# soma(a=9,b=1)

# def contador(* num):
#     tam = len(num)
#     print(f'Os valores {num} sao {tam}')

 
# contador(1,2,3,4,1,2,2)
# contador(2,2,1,12,2,1)
# contador(2,4,5,4,1,2)


# def dobra(lista):
#     pos = 0
#     while pos < len(lista):
#         lista[pos] *= 2
#         pos += 1

# lista = []
# for i in range(5):
#     numero = int(input('Digite um valor: '))
#     lista.append(numero)


# # dobra(lista)
# print(lista)

def soma(*valores):
    s = 0 
    for num in valores:
        s += num
    print(f'Somando os valores {valores} voce tem {s}')

soma(2,3)
soma(3,2,1,2)
soma(3,3,3)
