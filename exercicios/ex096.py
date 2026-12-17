# Faça um programa que tenha uma função chamada área(),
# que receba as dimensões de um terreno retangular (largura e comprimento) e mostre a área do terreno.

def area(l, c):
    a = l * c
    print(f'Um terreno com largura {l} m e comprimento {c} m, tem area de {a} m².')

area(float(input('largura: ')), float(input('comprimento: ')))
