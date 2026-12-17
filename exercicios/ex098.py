# Faça um programa que tenha uma função chamada contador(),
# que receba três parâmetros: início, fim e passo.
# Seu programa tem que realizar três contagens através da função criada:
# a) de 1 até 10, de 1 em 1
# b) de 10 até 0, de 2 em 2
# c) uma contagem personalizada

from time import sleep

def contador(inicio, final, passo):

    if passo < 0: #se for negativo ele buga, dai transforma p positivo
        passo *= -1
    if passo == 0: #se for zero ele n sai do canto, transformamos pra 1
        passo = 1
    if inicio < final: #inicio menor que o final
        c = inicio
        while c <= final:
            print(c, end = ' ')
            sleep(0.5)
            c += passo
        print('FIM')
    else:
        c = inicio
        while c >= final: #inicio maior que final
            print(c, end = ' ')
            sleep(0.5)
            c -= passo
        print('FIM')

contador(1, 10, 1) #A
contador(10, 1, 2) #B

inipers = int(input(' Inicio:  '))
finpers = int(input('Final:   '))
paspers = int(input('Passo:   '))
contador(inipers, finpers, paspers)
