menores = 0
maiores = 0

for i in range(1,8):
    nascimento = int(input('Em que ano você nasceu: '))
    idade = 2026 - nascimento
    if idade >= 21:
        maiores += 1    
    else:
        menores += 1

print(f'O total de maiores são {maiores} e menores {menores}')