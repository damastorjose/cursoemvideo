#Crie um programa que leia vários números inteiros pelo teclado.
# O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada.
# No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag).

num = 0
soma = 0
cont = 0
num = int(input('Digite um número (e for 999 vai parar): '))

while num != 999:
    soma += num #soma ja o 1° numero
    cont += 1 #conta 1 já do 1°
    num = int(input('Digite um número (e for 999 vai parar): '))

print(f'A soma dos {cont} digitos é {soma}.')
