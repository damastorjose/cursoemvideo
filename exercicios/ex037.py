#Escreva um programa em Python que leia um número inteiro qualquer e peça para o usuário escolher qual será a
# base de conversão: 1 para binário, 2 para octal e 3 para hexadecimal.

num = int(input('Digite um número inteiro: ')) #ler o numero inteiro

print(f'''Escolha a sua opção:
[ 1 ] BINÁRIO
[ 2 ] OCTAL
[ 3 ] HEXADECIMAL''')

opcao = int(input('Digite a sua opção: ')) #usuario escolher a base de conversao

if opcao == 1:
    print(f'O número {num} em binário é {bin(num)[2:]}') #coloquei [2:] para fatiar as posições 0 e 1, começa do 2
elif opcao == 2:
    print(f'O número {num} em octal é {oct(num)[2:]}')
elif opcao == 3:
    print(f'O número {num} em octal é {hex(num)[2:]}')
else:
    print(f'Digite uma opção válida')