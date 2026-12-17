#Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla. Depois disso,
# mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.

from random import sample #sample para nao repetir o numero

numeros = tuple(sample(range(1, 101), 5))
print(numeros)
print(max(numeros))
print(min(numeros))

