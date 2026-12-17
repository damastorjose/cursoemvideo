#Refaça o DESAFIO 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será
# formado:

#– EQUILÁTERO: todos os lados iguais
#– ISÓSCELES: dois lados iguais, um diferente
#– ESCALENO: todos os lados diferentes

a = float(input('Segmento a: '))
b = float(input('Segmento b: '))
c = float(input('Segmento c: '))

if a < (b + c) and b < (a + c) and c < (a + b):
    print('Os segmentos formam um triangulo.')
    if a == b == c:
        print(f'triângulo formado é EQUILÁTERO.')
    elif a != b != c:
        print(f'Este triângulo é ESCALENO.')
    else:
        print(f'Este triângulo e ISÓSCELES.')
else:
    print(f'Não formam um triângulo.')
