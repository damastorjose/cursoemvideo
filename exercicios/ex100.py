# Faça um programa que tenha uma lista chamada números e duas funções chamadas sorteia() e
# somaPar(). A primeira função vai sortear 5 números e vai colocá-los dentro da lista
# e a segunda função vai mostrar a soma entre todos os valores pares sorteados pela função anterior.

from random import randint


def sortedlist(lista):
    for i in range(0, 5):
        num = randint(1, 20)
        lista.append(num)
        print(f'{num} ', end = '')


def somapar(lista):
    soma = 0
    for v in lista:
        if v % 2 == 0:
            soma += v
    print(f'\nA soma dos valores pares de {lista} é {soma}.')


#def somapar(lista):
 #   soma = sum(v for v in lista if v % 2 == 0)
  #  print(f'Somando os valores pares de {lista}, temos {soma}.')


numeros = list()
sortedlist(numeros)
somapar(numeros)