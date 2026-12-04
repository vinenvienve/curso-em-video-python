nome = str(input('Digite seu nome: '))
print(nome.upper())
print(nome.lower())
print(len(nome)) 
nome1 = nome.split()[0]
quantidade = len(nome1)
print(quantidade)

nome = input('Digite seu nome: ').strip()
upper = nome.upper()
lower = nome.lower()
longo = len(nome) - nome.count(' ') 
nome1 = nome.split()[0]
quantidade = len(nome1)
print("Analisando seu nome...")
print(f'seu nome em letras maiúsculas é {upper}')
print(f'seu nome em letras minisculas é {lower}')
print(f'seu nome tem ao todo {longo}')
print(f'seu primeiro nome tem {quantidade} letras')




n = input('Digite seu numero: ')
s = '000' + n 
print(f'Unidade {s[-1]}')
print(f'Dezena {s[-2]}')
print(f'Centena {s[-3]}')
print(f'Milhar {s[-4]}')



txt = input('Digite sua cidade: ')
print(txt[:5] == 'Santo') 


x = input('Digite seu nome: ')
print('Silva' in x.lower()) 


a = input('Digite uma frase: ').lower().strip()
a1 = a.count('a')
a2 = a.find("a", 0)
a3 = a.rfind("a", +1)

print(a1)
print(a2)
print(a3)



txt = input('Digite seu nome: ').strip()
nome = txt.split()[0]
ultimo = txt.split()[-1]
print(f'Hola {txt}')
print(f'Seu primeiro nome é {nome} ')
print(f'E seu ultimo nome é {ultimo}')