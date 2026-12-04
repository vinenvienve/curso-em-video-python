print('Escolha qual conversao numerica vocer quer fazer: (1 para binario) (2 para octal) (3 para hexadecimal) ')
opcao = int(input('Qual opção voce quer? '))
num = int(input('Digite um numero: '))

if opcao == 1:
    print(bin(num)[2:])
elif opcao == 2:
    print(oct(num)[2:])
elif opcao == 3:
    print(hex(num)[2:])
else:
    print('Opção invalida')