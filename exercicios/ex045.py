#Crie um programa que faça o computador jogar Jokenpô com você.

from random import randint
from time import sleep

opcoes = ['Pedra', 'Papel', 'Tesoura']
pc = randint(0,2) #escolha do pc

print(f'Suas opções: \n'
    f'[ 0 ] PEDRA \n'
    f'[ 1 ] PAPEL \n'
    f'[ 2 ] TESOURA \n')

voce = int(input(f'Qual a sua jogada? ')) #sua escolha

print(f'JO')
sleep(1)
print(f'KEN')
sleep(1)
print(f'PO!!!')

print(f'Computador jogou {opcoes[pc]}') #pega a opção escolhida pelo pc e compara com a lista
print(f'Você escolheu {opcoes[voce]}')

if pc == 0:
    if voce == 0:
        print('Empate!')
    elif voce == 1:
        print('Você ganhou!')
    elif voce == 2:
        print('O computador ganhou!')
    else:
        print(f'Opção inválida')
elif pc == 1:
    if voce == 0:
        print('O computador ganhou!')
    elif voce == 1:
        print('Empate!')
    elif voce == 2:
        print('Você ganhou!')
    else:
        print(f'Opção inválida')
elif pc == 2:
    if voce == 0:
        print('Você ganhou!')
    elif voce == 1:
        print('O computador ganhou!')
    elif voce == 2:
        print('Empate!')
    else:
        print(f'Opção inválida')