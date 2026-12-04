print('BOAS VINDAS AO ATACADAO!!!!!!')

total = 0
menor = 0
mil = 0
menor = 0
contador = 0
repetir = "S"

while repetir == "S":
    produto = (input('Qual o nome do produto: '))
    valor_produto = float(input('Qual o valor do produto: '))

    total += valor_produto
    if valor_produto > 1000:
        mil += 1

    contador += 1

    if contador == 1:
        menor = valor_produto
    else:
        if valor_produto < menor:
            menor = valor_produto
            produto_barato = produto

    repetir = input('Deseja adicionar mais itens ? [S/N]').upper()

print(f'Foram {mil}° produtos acima de mil reais')
print(f'O total da compra deu {total}')
print(f'E o produto com menor preço foi {produto_barato} custando {menor}')