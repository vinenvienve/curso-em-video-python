Tabuada = 0
contador = 0
total = 10
while Tabuada >= 0:
        Tabuada = int(input('Qual tabuada você quer ver: '))
        if Tabuada < 0:
                break
        while contador < total:
                contador += 1
                print(f'{Tabuada} x {contador} = {Tabuada * contador}')
        contador = 0
        