# Exercício Python 085: Crie um programa onde o usuário possa digitar sete valores numéricos
# e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares.
# No final, mostre os valores pares e ímpares em ordem crescente.

numeros = [[],[]]
#pares = []
#impares = []

for n in range(1, 8):
    num = int(input(f'Digite o {n}° número: '))
    if num % 2 == 0:
        numeros[0].append(num)
    else:
        numeros[1].append(num)

#numeros.append(pares)
#numeros.append(impares)

numeros[0].sort()
numeros[1].sort()
print(numeros)
print(numeros[0])
print(numeros[1])

#print(sorted(pares)) #sorted só exibem o numero ordenado na tela, nao na variavel. use sort()
#print(sorted(impares))