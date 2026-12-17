#Aprimore o desafio anterior, mostrando no final:
# A) A soma de todos os valores pares digitados.
# B) A soma dos valores da terceira coluna.
# C) O maior valor da segunda linha.

matriz = []
soma_pares = coluna3 = 0


for l in range(0, 3):
    linha = []
    for c in range(0, 3):

        valor = int(input(f'Digite um valor para [{l}, {c}]: '))

        if valor % 2 == 0:
            soma_pares += valor
        if c == 2:
            coluna3 += valor

        linha.append(valor) #adiciona cada valor digitado na mesma linha
    matriz.append(linha) #depois de 3 valores, adiciona a linha[] em matriz[]

print()

for linha in matriz:
    for valor in linha:
        print(f'[{valor:^5}]', end='')
    print()

print(soma_pares)
print(coluna3)
print(max(matriz[1]))
#print(max(linha2))
