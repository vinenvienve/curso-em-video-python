frase = input('Digite uma frase: ').strip() .lower()
frase = frase.lower().replace(' ','')
invertida = ''
for i in range(len(frase)-1,-1,-1):
    invertida += frase[i]
if frase == invertida:
    print('É palíndromo')
else:
    print('Não é palíndromo')
