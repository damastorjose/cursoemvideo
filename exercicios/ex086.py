#Exercício Python 086: Crie um programa que declare uma matriz de dimensão 3×3
# e preencha com valores lidos pelo teclado. No final, mostre a matriz na tela,
# com a formatação correta.

matriz = []

for l in range(0, 3):
    linha = []
    for c in range(0, 3):
        valor = int(input(f'Digite um valor para [{l}, {c}]: '))
        linha.append(valor) #adiciona cada valor digitado na mesma linha
    matriz.append(linha) #depois de 3 valores, adiciona a linha[] em matriz[]

print()

for linha in matriz:
    for valor in linha:
        print(f'[{valor:^5}]', end='')
    print()
