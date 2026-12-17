
# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista.
# Caso o número já exista lá dentro, ele não será adicionado.
# No final, serão exibidos todos os valores únicos digitados, em ordem crescente.

numeros = []
while True:
    numero = int(input('Digite um número: '))

    if numero not in numeros:
        numeros.append(numero)
    else:
        print('Valor repetido não adicionado.')

    continuar = str(input('Deseja continuar? [ S ou N] ')).strip().upper()
    if continuar == 'N':
        break
print(numeros)
numeros.sort()
print(numeros)
