


pro = float(input('DIgite o preço produto escolhido: '))
vista = pro - (pro * 10 / 100)
parcelado = pro + (pro * 15 / 100)
print(f'A vista seu produdo fica {vista} e parcelado fica {parcelado}')



produto = int(input('Seu salario: '))
desconto = produto * 0.15
preco = produto + desconto 
print(f'seu novo salario é {preco}')    




produto = int(input('Digite seu produto: '))
desconto = produto * 0.05
preco = produto - desconto 
print(f'seu pedido fica {preco}')



altura = float(input('Informe a altura: '))
largura = float(input('Informe a largura: '))
area = largura * altura 
pintar = area / 2
print(f'A area total em metros é {area} e a quantidade necessaria de tinta é {pintar}')


num = float(input('Digite o valor que você quer converter: '))
con = num / 5.22
print(f'Com {num}, você consegue {con:.2} dolares')


tabuada = int(input('informe a tabuada: '))
for i in range (1,11) :
     print(f'{i * tabuada}')

metros = float(input('Insira o valor que você quer converter: '))
km = metros / 1000
hm = metros / 100
dam = metros / 10
dm = metros * 10
centimetro = metros * 100
milimetros = metros * 1000

print(f'Voce tem {km} kilometros, {hm} hectometros, {dam} decametros, {dm} decimetros, {centimetro} centimetros e {milimetros} milimetros')



nota1 = float(input('Fale sua nota betinha: '))
nota2 = float(input('Fale sua outra nota betinha: '))

media = (nota1 + nota2) / 2

print(f"tirando {nota1} e {nota2} sua media é {media}")

n1 = int(input('Insira um valor: '))
dobro = n1 * 2
triplo = n1 * 3
raiz = n1 ** (1/2)
print(f"O valor dobrado é {dobro}, o triplo {triplo}, e a raiz {raiz}")








real = float(input('Informe a quantidade de reais: '))
dolar = real / 3.27
print(f'Você consegue comprar {dolar:.2f} dolares com esse valor ')








numero = int(input('Insira um valor: '))
sucessor = numero + 1
antecessor = numero - 1
print(f"O numero sucessor é {sucessor} e o antecessor é {antecessor}")



