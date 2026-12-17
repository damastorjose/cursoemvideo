#Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final,
# mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

lista = []
c = 0

while c <= 4:
     valor = int(input('Digite um valor: '))
     lista.append(valor)
     c += 1

print(f'Valores digitados: {lista}')

maximo = max(lista)
minimo = min(lista)

print(f'\nO minimo é {minimo} nas posições: ', end='')
for indice, valor in enumerate(lista):
    if valor == minimo:
        print(f'{indice}', end=' ') #imprime o índice de todos os mínimos

print(f'\nO máximo é {maximo} nas posições: ', end='')
for indice, valor in enumerate(lista):
    if valor == maximo:
        print(f'{indice}', end=' ') #imprime o índice de todos os máximos
