# Desenvolva um programa que leia o comprimento de três retas e diga ao usuário
# se elas podem ou não formar um triângulo.

a = float(input('Segmento a'))
b = float(input('Segmento b'))
c = float(input('Segmento c'))

if a < (b + c) and b < (a + c) and c < (a + b):
    print('Os segmentos formam um triangulo.')
else:
    print(f'Não formam.')
