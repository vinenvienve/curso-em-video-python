
import math
import random
import pygame
import time

num = float(input('Digite seu numero: '))
int = math.trunc(num)
print(f'Seu numero inteiro é {int}')



pygame.mixer.init()
pygame.mixer.music.load("Symphony No. 5 (by Beethoven) - Beethoven.mp3")
pygame.mixer.music.play()
time.sleep(10)

alunos = ['luiz' , 'bruno', 'felipe', 'joao']



sort = random.choice(alunos)
sort2 = random.sample(alunos, len(alunos))
print(f'Quem vai apagar o quadro hoje é o {sort}')
print(f'Quem vai apresentar hoje  é o {sort2}')





valor = int(input('Digite seu angulo: '))
sin = math.sin(math.radians(valor))
cos = math.cos(math.radians(valor))
tan = math.tan(math.radians(valor))
print(f'O valor do seno é {sin:.2}, do cosseno é {cos:.2} e do tangente é {tan:.2}')

cateto = float(input('Digite o valor do cateto oposto: '))
cateto2 = float(input('Digite o  valor adjacente: '))
hipotenusa = math.hypot(cateto, cateto2)
print(f'O valor do cateto oposto {cateto} e o valor do cateto adjacente {cateto2}, resulta em {hipotenusa:.2}')


