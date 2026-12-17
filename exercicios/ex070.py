# Crie um programa que leia o nome e o preço de vários produtos.
# O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
# A) qual é o total gasto na compra.
# B) quantos produtos custam mais de R$1000.

totgasto = prodmil = 0

while True:

    produto = str(input('Nome do produto: ')).strip().upper()
    preco = float(input('Preço: R$ '))
    totgasto += preco

    if preco > 1000:
        prodmil += 1

    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar [ S/N ]? ')).strip().upper()[0]

    if continuar == 'N':
        break

print(f'O valor total da compra é R$ {totgasto:.2f}.')
print(f'{prodmil} produtos custam mais de R$ 1000,00.')