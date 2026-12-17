## Crie um algoritmo que leia um número, mostre seu dobro, triplo e raiz quadrada.

num = float(input('diga um numero: '))
d = num*2
t = num*3
root = num**(1/2)
print('O número escolhido é {}, cujo dobro vale {}. o triplo {} e, por fim, \n '
      'sua raíz quadrada é {:.2f}'.format(num, d, t, root))