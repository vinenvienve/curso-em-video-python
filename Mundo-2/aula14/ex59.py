num1 = float(input('Digite um valor: '))
num2 = float(input('Digite outro valor: '))
opcao = 0

while opcao != 5:

    print('[1] para somar')
    print('[2] para multiplicar')
    print('[3] para maior')
    print('[4] para movos numeros')
    print('[5] para sair')

    opcao = int(input('Digite qual operação você quer realizar: '))


    if opcao == 1:
        soma = num1 + num2
        print('='*45)
        print(f'O valor da soma é {soma}')
        print('='*45)

    elif opcao == 2:
        multiplicar = num1 * num2
        print('='*45)
        print(f'O valor da multiplicação é {multiplicar}')
        print('='*45)

    elif opcao == 3:
        if num1 > num2:
            print('='*45)
            print(f'O maior é {num1}')
            print('='*45)

        elif num2 > num1:
            print('='*45)
            print(f'O maior é {num2}')
            print('='*45)

        else:
            print('='*45)
            print(f'Os numeros sao iguais')  
            print('='*45)

    elif opcao == 4:
        print('='*45)
        num1 = float(input('Digite o novo valor: '))
        num2 = float(input('Digite o outro novo valor: '))
        print('='*45)

    elif opcao == 5:
        print('='*45)
        print('Final')
        print('='*45)



    else:
        print('Opção invalida')


    