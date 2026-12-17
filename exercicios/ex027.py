# Faça um programa que leia o nome completo de uma pessoa,
# mostrando em seguida o primeiro e o último nome separadamente.

nome = input('Diga seu nome completo: ').strip().split()
#primeiro = nome[0]
#ultimo = nome[-1]
print(f'{nome[0]} \n'
      f'{nome[-1]}')

