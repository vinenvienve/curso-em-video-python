num = int(input('Quantos termos da sequencia de Fibonacci você deseja mostrar: '))

primeiro = 0
segundo = 1
contador = 0
while contador < num:
    print(primeiro)
    proximo = primeiro + segundo
    primeiro = segundo
    segundo = proximo
    contador += 1
