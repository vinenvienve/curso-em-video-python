idade = int(input('Digite o ano que você nasceu: '))
alistamento = 2026 - idade
tempo_falta = 18 - alistamento
tempo_passou = alistamento - 18
if alistamento < 18:
    print(f'Voce ainda vai se alistar e falta {tempo_falta} ano para se alistar')
elif alistamento == 18:
    print('Voce esta no ano de alistamento')
else:
    print(f'ja passou do tempo de alistamento em {tempo_passou} anos')


    