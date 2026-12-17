# Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o menor peso lidos.

lista_pesos = []
for c in range(1, 6):
    peso = float(input('Digite seu peso em Kg: '))
    lista_pesos.append(peso)

print(f'O maior peso foi {max(lista_pesos)} e o menor foi {min(lista_pesos)}.')
