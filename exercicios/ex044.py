#Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e
# condição de pagamento:
#– à vista dinheiro/cheque: 10% de desconto
#– à vista no cartão: 5% de desconto
#– em até 2x no cartão: preço formal
#– 3x ou mais no cartão: 20% de juros

preco = float(input('Valor do produto: R$ '))
print('Escolha a forma de pagamento: \n'
    '[ 1 ] À VISTA DINHEIRO/CHEQUE: 10% DE DESCONTO \n'
    '[ 2 ] À VISTA CARTÃO: 5% DE DESCONTO \n'
    '[ 3 ] 2X NO CARTÃO: PREÇO FORMAL \n'
    '[ 4 ] 3X OU MAIS NO CARTÃO: 20% DE JUROS')
opcao = int(input('Escolha a sua opção: '))

if opcao == 1:
    preco = preco - preco * 0.1
    print(f'O preço final é R$ {preco:.2f}.')
elif opcao == 2:
    preco = preco - preco * 0.05
    print(f'O preço final é R$ {preco:.2f}.')
elif opcao == 3:
    print(f'O preço final é R$ {preco:.2f}.')
elif opcao == 4:
    preco = preco + preco * 0.2
    qtddparcela = int(input('Quantas parcelas: '))
    parcela = preco / qtddparcela
    print(f'O preço final é R$ {preco:.2f}, com {qtddparcela} parcelas de R$ {parcela:.2f}')
else:
    print(f'Opção invalida)')
