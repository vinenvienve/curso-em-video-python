
lista = []
for i in range(1,6):
    lista.append(int(input('Digite um valor: ')))
maior = lista[0]
menor = lista[0]

for numero in lista:
    if numero > maior:
        maior = numero  
        
    if numero < menor:
        menor = numero

for i in range(len(lista)):
    if lista[i] == menor:
        print(f'menor valor {menor} encontrado na posiçao {i}')
    if lista[i] == maior:
        print(f'Maior valor {maior} encontrado na posiçao {i}')
        
