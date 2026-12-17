# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triangulo retangulo.
# Calcule e mostre o comprimento da hipotenusa.

# Ao chamar só o comando que queremos (hypot) não precisa colocar o math.hypot.

from math import hypot
co = float(input('Cateto oposto: '))
ca = float(input('Cateto adjacente: '))
hi = hypot(co, ca)
print(f'{hi:.2f}')

# Abaixo ao importar a bib completa, é necessário o math antes da função (math.hypot)

import math
co = float(input('Cateto oposto: '))
ca = float(input('Cateto adjacente: '))
# hi = sqrt(co ** 2 + ca ** 2)
hi = math.hypot(co, ca)
print(f'{hi:.2f}')
