# Crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira.

num = float(input('Digite um valor: '))
print(f'{int(num)}')

from math import floor
num = float(input('Digite um valor: '))
print(f'{floor(num)}')
