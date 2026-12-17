# Escreva um programa que faça o computador “pensar” em um número inteiro entre 0 e 5
# e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.


import random
import time
comput = random.randint(0, 5) #o pc sorteia um número de 0 a 5
print(f'Vou pensar em um número entre 0 e 5. Tente adivinhar...')
num = int(input('Em que número eu pensei? '))
print(f'PROCESSANDO...')
time.sleep(2) #ele para 2 segundos pra fazer um drama
if num == comput:
    print(f'PARABÉNS! Você consegui me vencer!')
else:
    print(f'GANHEI! Eu pensei no número {comput} e não no {num}!')
