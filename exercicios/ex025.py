#  Crie um programa que leia o nome de uma pessoa e diga se ela tem “Silva” no nome.

nome = input('Digite seu nome: ').strip()
#encontre = 'Silva' in nome.title()
print(f'Será que seu nome tem Silva? {'Silva' in nome.title()}')

