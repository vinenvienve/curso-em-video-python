
nome = input('Digite seu nome: ')
ano = int(input('Digite seu ano de nascimento: '))
idade = 2026 - ano 

carteira = int(input('Digite sua CTPS: '))
if carteira != 0:
    ano_contratado = int(input('Digite o ano de contratação: '))
    aposentadoria = (ano_contratado - ano ) + 35
    salario = float(input('Qual seu salario: '))

    print('='*30)

    valores = {'Nome': nome , 'Idade': idade, 'Ano de Contratação': ano_contratado, 'Salario': salario, 'Aposentadoria': aposentadoria}

    for c,v in valores.items():
        print(f'{c} tem o valor {v}')
else:
    valores2 = {'Nome': nome , 'Idade': idade , 'CTPS': carteira}

    for c,v in valores2.items():
        print(f'{c} tem o valor {v}')