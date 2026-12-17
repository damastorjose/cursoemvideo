# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final,
# mostre os 10 primeiros termos dessa progressão.

print('=' * 30)
print(f'10 TERMOS DE UMA PA'.center(30))
print('=' * 30)

a_1 = int(input('Primeiro termo: '))
r = int(input('Razão: '))
for n in range (1, 11):
   a_n = a_1 + (n - 1) * r #PA
   print(f'{a_n} ->', end=' ')

print('ACABOU!')
