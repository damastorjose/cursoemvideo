# Faça um programa que leia nome e peso de várias pessoas,
# guardando tudo em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas mais pesadas.
# C) Uma listagem com as pessoas mais leves.

cadastro = []
dados = []
totpess = pesadas = leves =0

while True:

    nome = str(input('Digite seu nome: ')).strip()
    peso = float(input('Peso: '))
    dados.append(nome)
    dados.append(peso)
    cadastro.append(dados[:])

    if dados[1] > 100:
        pesadas += 1
    else:
        leves += 1

    dados.clear()
    totpess += 1

    opcao = str(input('Quer cadastrar mais pessoas? [S/N] ')).upper().strip()
    if opcao == 'N':
        break

print(cadastro)
print(f'Total de pessoas cadastradas: {totpess}')
print(pesadas)
print(leves)