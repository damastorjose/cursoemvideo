# Faça um programa que leia um ano qualquer e mostre se ele é bissexto.

num = int(input('Me diga um ano: '))
div4 = num % 4
div100 = num % 100
div400 = num % 400
if div4 == 0 and div100 != 0 or div400 == 0: #divide por 4 mas n divide por 100 ou divide por 400
    print(f'O ano {num} é bissexto.')
else:
    print(f'O ano {num} não é bissexto!')
