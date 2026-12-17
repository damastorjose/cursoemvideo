# Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80Km/h,
# mostre uma mensagem dizendo que ele foi multado. A multa vai custar R$7,00 por cada Km acima do limite.

vel = float(input('Qual a velocidade do carro? '))
if vel > 80:
    print(f'Você foi multado!')
else:
    print(f'Não multado!')
multa = (vel - 80) * 7
print(f'O valor da sua multa é R$ {multa:.2f}')
