n1 = float(input('Digite sua primeira nota'))
n2 = float(input('Digite sua segunda nota'))
m = (n1 + n2) / 2
print(f'A sua media foi {m}')
if m >= 7:
    print('Aprovado')
else:
    print('Reprovado')