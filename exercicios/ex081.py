# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, mostre:
# A) Quantos números foram digitados.
# B) A lista de valores, ordenada de forma decrescente.
# C) Se o valor 5 foi digitado e está ou não na lista.

numeros = []

while True:
    numero = int(input('Digite um número: '))
    numeros.append(numero)

    continuar = str(input('Deseja continuar? [ S ou N] ')).strip().upper()

    if continuar == 'N':
        break
qtddelementos = len(numeros) #qtdd de elementos na lista

print(qtddelementos)
numeros.sort(reverse = True)
print(numeros)

if 5 in numeros:
    print('5 já faz parte')
else:
    print('5 não está na lista')
