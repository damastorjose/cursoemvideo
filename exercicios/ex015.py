# Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a qtdd
# de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$ 60,00 por dia
# e R$ 0,15 por Km rodado.

km = float(input('Informe quantos Km percorridos durante o período alugado: '))
diarias = int(input('Quantas diárias? '))
preco = diarias * 60 + km * 0.15
print(f'{preco:.2f}')

