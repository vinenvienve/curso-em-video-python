peso = float(input('Digite sua peso: '))
altura = float(input('Digite sua altura: '))

imc = peso / (altura**2)

if imc < 18.5:
    print(f'Abaixo do peso com imc {imc:.2f}')
elif imc  <= 25:
    print(f'Peso ideal com imc {imc:.2f}')
elif imc <= 30:
    print(f'Sobrepeso com imc {imc:.2f}')
elif imc <= 40:
    print(f'Obesidade com imc {imc:.2f}')
else:
    print(f'Obesidade mórbida com imc {imc:.2f}')