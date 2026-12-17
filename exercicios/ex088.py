# Faça um programa que ajude um jogador da MEGA SENA a criar palpites.
# O programa vai perguntar quantos jogos serão gerados e vai sortear
# 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.

from random import sample

jogos = []
qtdd = int(input('Quantos jogos? '))

for c in range(0, qtdd):
    numero = sample(range(1, 61), 6)
    numero.sort()
    jogos.append(numero)

print(f'{jogos}')

