#Crie um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência.
#No final, mostre uma listagem de preços, organizando os dados em forma tabular.

lista = ('Lapis', 1.75, 'Borracha', 2,'Caderno', 15.90)

for posicao in range(0, len(lista)):
    if posicao % 2 == 0:
        print(f'{lista[posicao]:.<30}', end=' ')
    else:
        print(f'R$ {lista[posicao]:>5.2f}')