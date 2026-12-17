# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do sen, cos e tan desse ângulo.

'''import math
ang = float(input('Me diga um ângulo: '))
seno = math.sin(math.radians(ang)) #tem que converter para radiano!!!
cos = math.cos(math.radians(ang))
tg = math.tan(math.radians(ang))
print(f'Para o ângulo {ang:.2f}, o seno equivale a {seno:.2f}, o cosseno {cos:.2f} e a a tangente {tg:.2f}')'''

from math import sin, cos, tan, radians
ang = float(input('Me diga um ângulo: '))
print(f'{sin(radians(ang)):.2f}, {cos(radians(ang)):.2f}, {tan(radians(ang)):.2f}')

