#  Faça um programa que leia três números e mostre qual é o maior e qual é o menor.

'''n1 = int(input('Numero 1: '))
n2 = int(input('Numero 2: '))
n3 = int(input('Numero 3: '))
lista = [n1, n2, n3]
print(f'{lista}')
print(f'O maior número da lista é {max(lista)} e o mínimo é {min(lista)}')'''

#Acima fizemos sem if, jogando os numeros numa lista e pegando o maximo e o minimo valor.

a = int(input('Numero 1: '))
b = int(input('Numero 2: '))
c = int(input('Numero 3: '))
menor = a
if b < a and b < c:
    menor = b
if c < a and c < b:
    menor = c
print(f'O valor é {menor}')
maior = a
if b > a and b > c:
    maior = b
if c > a and c > b:
    maior = c
print(f'O valor é {maior}.')

