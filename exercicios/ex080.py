
# Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista,
# já na posição correta de inserção (sem usar o sort()). No final, mostre a lista ordenada na tela.

numeros = []

for contador in range(0,5):
    numero = int(input('Digite um valor: '))

    if contador == 0 or numero > numeros[-1]: #o primeiro e o último valor sao adicionados automaticamente
        numeros.append(numero) #append adiciona no final da lista

    else:
        posicao = 0
        while posicao < len(numeros):
            if numero <= numeros[posicao]:
                numeros.insert(posicao, numero)
                break
            posicao += 1

print(numeros)