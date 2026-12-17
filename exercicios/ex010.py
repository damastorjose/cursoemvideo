## crie um programa que leia quanto de dinheiro uma pessoa tem na carteira
## e mostre quantos dólares ela pode comprar.

din = float(input('Quanto dinheiro em R$ vc tem? '))
dol = din / 3.27
print('Você tem US$ {:.2f}'.format(dol))
