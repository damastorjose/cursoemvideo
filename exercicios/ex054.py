# Crie um programa que leia o ano de nascimento de sete pessoas.
# No final, mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores.

from datetime import date

hoje = date.today().year
maior = 0
menor = 0

for pess in range(1, 8):
    anonasc = int(input(f'Digite o de nascimento da {pess}° pessoa: '))
    idade = hoje - anonasc
    if idade >= 18:
         maior += 1
    else:
        menor += 1
print(f'Temos {maior} pessoas de MAIOR e {menor} de MENOR.')