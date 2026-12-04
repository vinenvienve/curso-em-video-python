valor_casa = float(input('Qual o valor da casa? '))
salario = float(input('Qual o seu salario? '))
anos = int(input('Em quantos anos você pretende pagar a casa? '))

conta = valor_casa / (anos * 12)
if conta > salario * 0.30:
    print('Emprestimo Negado')
    print(f'Voce nao pode pagar a casa senhor. Seu salário de {salario} nao cobre o valor da prestaçao de {conta:.2f}')
else:
    print('Emprestimo concedido')
    print(f'Voce pode pagar a casa senhor com o total da parcela sendo {conta:.2f}')


