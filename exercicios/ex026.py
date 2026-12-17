# Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra “a”,
# em que posição ela aparece a primeira vez e em que posição ela aparece a última vez.

frase = input('Digite uma frase: ').strip().lower()
vezes = frase.count('a')
print(f'{vezes}')
primeira = frase.find('a') #aqui ele diz onde acontece a primeira ocorrencia
print(f'{primeira}')
ultima = frase.rfind('a') #aqui ele diz onde acontece a ultima ocorrencia
print(f'{ultima}')
