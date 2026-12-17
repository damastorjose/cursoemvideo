# Crie um módulo chamado moeda.py que tenha as funções incorporadas aumentar(), diminuir(), dobro()
# e metade(). Faça também um programa que importe esse módulo e use algumas dessas funções.

import moeda

preco = float(input('Digite o preço: R$ '))
taxa = int(input('Qual a taxa (%): '))

print(f'Aumentando {taxa} % de R$ {preco:.2f} temos R$ {moeda.aumentar(preco, taxa):.2f}')
print(f'Diminuindo {taxa} % de R$ {preco} temos R$ {moeda.diminuir(preco, taxa):.2f}')
print(f'O dobro de R$ {preco:.2f} é R$ {moeda.dobro(preco)}')
print(f'A metade de R$ {preco:.2f} é R$ {moeda.metade(preco)}')