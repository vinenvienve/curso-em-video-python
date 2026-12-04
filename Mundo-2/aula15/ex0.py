# cont = 0
# while True:
#     print(cont)
#     cont += 1

n = cont = 0
while n != 999:
    n = int(input('Digite um numero: '))
    if n == 999:
        break
    cont += n
print(cont)


