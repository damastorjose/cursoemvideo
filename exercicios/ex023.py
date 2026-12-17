# Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados.


num = int(input('Diga um numero: '))
u = num // 1 % 10 #divide por 10 e pegou o resto da divisao
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print(f'Unidade: {u}')
print(f'Dezena: {d}')
print(f'Centena: {c}')
print(f'Milhar: {m}')
