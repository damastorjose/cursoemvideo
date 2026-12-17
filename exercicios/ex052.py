#  Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.

num = int(input('Digite um número INTEIRO: '))
total = 0

if num <= 1:
    print(f'Esse número NÃO é primo')
else:
    for c in range(1, num + 1):
        if num % c == 0:
            total += 1
    print(f'O número {num} foi divisível {total} vezes.')
    if total == 2:
        print(f'O número é PRIMO.')
    else:
        print(f'NÃO é primo.')
