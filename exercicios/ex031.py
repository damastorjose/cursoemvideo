# Desenvolva um programa que pergunte a distância de uma viagem em Km. Calcule o preço da passagem,
# cobrando R$0,50 por Km para viagens de até 200Km e R$0,45 parta viagens mais longas.

dist = float(input('Qual a distância da viagem em Km? '))
if dist <= 200:
    passagem = dist * 0.50
else:
    passagem = dist * 0.45
print(f'O valor da passagem é R$ {passagem:.2f}')
