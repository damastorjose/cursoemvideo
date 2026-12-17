## Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média.

n1 = float(input('Nota 1: '))
n2 = float(input('Nota 2: '))
media = (n1+n2)/2
print('A nota 1 é {} e a nota é {}, logo, a média é {:.2f}.'.format(n1, n2, media))
