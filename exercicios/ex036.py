# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa. Pergunte o valor da casa,
# o salário do comprador e em quantos anos ele vai pagar. A prestação mensal não pode exceder 30% do salário
# ou então o empréstimo será negado.

valor_casa = float(input('Qual o valor da casa? R$ '))
salario = float(input('Qual o seu salário? R$ '))
tempo_meses = int(input('Quantos meses pretende pagar? '))
prestacao = valor_casa / tempo_meses

if prestacao <= salario * 0.3:
    print(f'''Empréstimo APROVADO no valor R$ {valor_casa:.2f} com a prestação de R$ {prestacao:.2f} durante {tempo_meses} meses!''')
else:
    print(f'Empréstimo NEGADO!')
