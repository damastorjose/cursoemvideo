#Crie um programa que leia vários números inteiros pelo teclado.
# No final da execução, mostre a média entre todos os valores.
# O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

num = int(input('Digite um número inteiro: '))
soma = num
cont = 1
opcao = 1

while opcao == 1:
    num = int(input('Digite um número inteiro: '))
    soma += num
    cont += 1
    print('=' * 30)
    print('DIGITE [ 1 ] PARA CONTINUAR. QUALQUER OUTRA TECLA PARA SAIR.')
    opcao = int(input('OPÇÃO: '))
    print('=' * 30)

media = float(soma/cont)
print(f'A média é {media:.1f}. Foram {cont} números, somando {soma}.')
