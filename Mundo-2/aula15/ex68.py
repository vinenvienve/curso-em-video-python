import random
vitorias = 0
while True:
    valor = int(input('Digite um valor: '))
    computador = random.randint(1,10)
    impar_par = input('Par ou Ímpar: [P/I]').upper()
    soma = valor + computador
    if soma % 2 == 0 and impar_par == 'P':
            print('par, você ganhou') 
    elif soma % 2 != 0 and impar_par == 'I':
        print('Impar, você ganhou')
    else:
         print('O computador venceu')
         break
    vitorias += 1
print(f'Você jogou {valor} e o computador jogou {computador}. Total: {soma}')
print(f'Voce conseguiu vencer {vitorias}° ate perder')
