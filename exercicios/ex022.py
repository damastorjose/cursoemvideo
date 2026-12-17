# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiusculas e minusculas;
# Quantas letras ao todo sem considerar espaços
# Quantas letras tem o primeiro nome.

nome = input('Digite seu nome completo: ').strip() #o strip elimina espaços em branco desnecessários
print(f'Seu nome com todas as letras maiusculas é {nome.upper()}.')
print(f'Seu nome com todas as letras minusculas é {nome.lower()}.')
print(f'Seu nome possui {len(nome) - nome.count(' ')} letras.') #qtdd total de letras menos os espaços
print(f'Seu primeiro nome tem {nome.find(' ')} letras.') #encontre o 1° espaço
lista = nome.split() #aqui pedi pra ele formar uma lista e cada entrada é uma palavra
print(f'Seu primeiro nome tem {len(lista[0])} letras.') #so depois pedi pra ele contar qnts letras tem o 1° nome
