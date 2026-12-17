#Exercício Python 059: Crie um programa que leia dois valores e mostre um menu na tela:
#[ 1 ] somar
#[ 2 ] multiplicar
#[ 3 ] maior
#[ 4 ] novos números
#[ 5 ] sair do programa
#Seu programa deverá realizar a operação solicitada em cada caso.

num1 = int(input('Primeiro número: '))
num2 = int(input('Segundo número: '))
print('=' * 30)
opcao = 0

while opcao != 5:
    print('=' * 30)
    opcao = int(input(f'[ 1 ] somar \n'
                      '[ 2 ] multiplicar \n'
                      '[ 3 ] maior \n'
                      '[ 4 ] novos números \n'
                      '[ 5 ] sair do programa \n'
                      '>>>>> Escolha uma opção: '))
    print('=' * 30)
    if opcao == 1:
        print(f'O resultado é {num1} + {num2} = {num1 + num2}')
        print('=' * 30)

    elif opcao == 2:
        print(f'O resultado é {num1} x {num2} = {num1 * num2}')
        print('=' * 30)

    elif opcao == 3:
        print(f'O maior número entre {num1} e {num2} é {max(num1, num2)}')
        print('=' * 30)

    elif opcao == 4:
        print('Digite novos números.')
        num1 = int(input('Primeiro número: '))
        num2 = int(input('Segundo número: '))
        print('=' * 30)

    else:
        print('Opção inválida. Tente novamente.')

print('Fim do programa') #se apertar 5 vem direto pra cá