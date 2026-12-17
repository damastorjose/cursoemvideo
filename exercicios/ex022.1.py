# Crie um programa que leia o nome completo de uma pessoa e mostre:
# Quantas letras ao todo sem considerar espaços
# Quantas letras tem o primeiro nome.

nome = input('Nome: ')
nome1 = "".join(nome.split()) #faz 1 lista e dps junta tudo sem espaço, join precisa de objeto iteravel listas, tuplas
print(f'{len(nome1)}') #mostra o tamanho depois de juntar
nome2 = nome.split()
print(f'{len(nome2[0])}')
