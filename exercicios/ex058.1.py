from random import randint

pc = randint(0, 10)
jogador = -1
count = 0

while jogador != pc:
    jogador = int(input('Qual seu palpite? '))
    count += 1
print(f'Vê tentou {count} vezes para acertar.')