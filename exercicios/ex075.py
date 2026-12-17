#Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
#A) Quantas vezes apareceu o valor 9.
#B) Em que posição foi digitado o primeiro valor 3.
#C) Quais foram os números pares.

num1 = int(input('Digite um numero inteiro: '))
num2 = int(input('Digite um numero inteiro: '))
num3 = int(input('Digite um numero inteiro: '))
num4 = int(input('Digite um numero inteiro: '))
valores = (num1, num2, num3, num4)
print(valores)
print(f'O valor 9 apareceu {valores.count(9)} vezes.')
if 3 in valores:
    print(f'O valor 3 apareceu na {valores.index(3) + 1} posição.')
else:
    print(f'O valor 3 não apareceu.')
for n in valores:
    if n % 2 == 0:
        print(f'Os valores pares é/são {n}')
