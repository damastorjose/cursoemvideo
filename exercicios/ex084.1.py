# Faça um programa que leia nome e peso de várias pessoas,
# guardando tudo em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas mais pesadas.
# C) Uma listagem com as pessoas mais leves.

cadastro = []
dados = []

while True:

    nome = input('Digite seu nome: ').strip()
    peso = float(input('Peso: '))
    dados.append(nome)
    dados.append(peso)
    cadastro.append(dados[:])
    dados.clear()

    opcao = input('Quer cadastrar mais pessoas? [S/N] ').upper().strip()
    while opcao not in ('S', 'N'):
        opcao = input('Opção inválida. Quer cadastrar mais pessoas? [S/N] ').upper().strip()

    if opcao == 'N':
        break

pesos = []
for pessoa in cadastro:
    pesos.append(pessoa[1])
maior_peso = max(pesos)
menor_peso = min(pesos)

mais_pesadas = []
mais_leves = []

for pessoa in cadastro:
    if pessoa[1] == maior_peso:
        mais_pesadas.append(pessoa[0])
    if pessoa[1] == menor_peso:
        mais_leves.append(pessoa[0])

print('-' * 40)
print(f'Total de pessoas cadastradas: {len(cadastro)}')
print(f'Maior peso: {maior_peso} kg. Pessoas mais pesadas: {mais_pesadas}')
print(f'Menor peso: {menor_peso} kg. Pessoas mais leves: {mais_leves}')
