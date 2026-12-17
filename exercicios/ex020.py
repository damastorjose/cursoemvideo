# Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada para uma apresentação
# de trabalho.

import random
a1 = input('Aluno 1: ')
a2 = input('Aluno 1: ')
a3 = input('Aluno 1: ')
a4 = input('Aluno 1: ')
alunos = [a1, a2, a3, a4]
print(f'{random.sample(alunos, 4)}') # escolhe k elementos SEM repetição

#random.choices(lista, k) aqui permite repetição

a1 = input('Aluno 1: ')
a2 = input('Aluno 1: ')
a3 = input('Aluno 1: ')
a4 = input('Aluno 1: ')
alunos = [a1, a2, a3, a4]
random.shuffle(alunos) #shuffle embaralha a lista
print(f'{alunos}')
