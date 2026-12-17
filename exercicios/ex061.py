#  lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos da progressão usando a estrutura while.

a0 = int(input('Primeiro termo: '))
razao = int(input('Razão: '))

contador = 1
while contador <= 10:

    print(f'{a0}', end=' -> ')
    contador+= 1
    a0 += razao #a_n

print('FIM')