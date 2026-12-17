# Faça um programa que tenha uma função chamada maior(), que receba vários parâmetros
# com valores inteiros. Seu programa tem que analisar todos os valores e dizer qual deles é o maior.

from time import sleep

def maior(*num): #gera uma tupla num = ()
    print('-=' * 25)
    print('Analisando os valores passados...')

    for valor in num:
        print(f'{valor} ', end='', flush=True)
        sleep(0.3)

    maior_valor = max(num, default=0) #default=0 para não gerar valueerror se a tupla tiver vazia

    print(f'\nForam informados {len(num)} valores ao todo.')
    print(f'O maior valor informado foi {maior_valor}.')


# Programa Principal
maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()
