#  Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso,
#  de zero até vinte. Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.


extenso = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze',
           'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')

while True: #loop infinito
    num = int(input('Digite um número entre 0 e 20: '))
    if 0 <= num <= 20: #se o nuemro estiver nesse intervalo ele para e imprime
        break
    print(f'Tente novamente. Digite um número entre 0 e 20: ') #se o numero for forado intervalo ele pede novamente

print(f'Você digitou o número {extenso[num]}.')
