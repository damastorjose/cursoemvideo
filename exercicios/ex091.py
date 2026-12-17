# Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios.
# Guarde esses resultados em um dicionário em Python. No final, coloque esse
# dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.

from random import randint
from operator import itemgetter

resultado = dict()

for n in range (1, 5):
    resultado[f'jogador{n}']= randint(1, 6)

print()
print(resultado)
print()

for k, v in resultado.items(): #isso gera uma lista com tuplas dentro [()]
    print(f'O {k} tirou {v} no dado.')

ranking = dict(sorted(resultado.items(), key=itemgetter(1), reverse=True))

for i, (k, v) in enumerate(ranking.items(), start=1):
    print(f'  {i}º lugar: {k} com {v}.')

print(resultado.items())