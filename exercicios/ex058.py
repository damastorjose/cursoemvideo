# Melhore o jogo do DESAFIO 28 onde o computador vai “pensar” em um número entre 0 e 10.
# Só que agora o jogador vai tentar adivinhar até acertar,
# mostrando no final quantos palpites foram necessários para vencer.

from random import randint

computador = randint(0, 10) #computador sorteia entre 0 e 10

print('Acabei de pensar em um número entre 0 e 10.')
print('Será que você consegue adivinhar qual foi?')

acertou = False #começa em false pq ainda não acertamos
tentativas = 0

while not acertou: #enquanto não acertou. enquanto
    jogador = int(input('Qual é seu palpite? '))
    tentativas += 1

    if jogador == computador:
        acertou = True

print(f'Acertou com {tentativas} tentativas. Parabéns!')

