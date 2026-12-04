preço = float(input('Qual o preço do produto? '))
forma = int(input('Qual a forma de pagamento? (1 para a vista ou cheque) (2 para o cartão) (3 para 2x no cartao) (4 para 3x ou mais no cartao): '))

if forma == 1:
    valor = preço * (10 / 100)
    preço -= valor
    print(f'O total sai {preço}')

elif forma == 2:
    valor = preço * (5 / 100)
    preço -= valor
    print(f'O total sai {preço}')

elif forma == 3:
    valor = preço
    parcela = valor / 2
    print(f'O total sai {preço} com 2 parcelas de {parcela}')
elif forma == 4:
    valor = preço * 0.20
    preço += valor
    total_parcela = int(input('Quantas parcelas? '))
    parcela = preço / total_parcela
    print(f'O total sai {preço} com {total_parcela} de {parcela:.2f} reais')

else:
    print('Opcão invalida')