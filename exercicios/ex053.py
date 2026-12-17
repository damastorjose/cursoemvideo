# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.

frase = str(input('Escreva uma frase: ')).strip().upper()
lista = frase.split() #joga as palavras numa lista
junto = ''.join(lista) #'' diz pelo que vc quer separar
inverso = junto[::-1] #inverte a string
print(f'O inverso de {junto} é {inverso}.')

if junto == inverso:
    print(f'Temos um palíndromo.')
else:
    print(f'Não forma um palíndromo.')