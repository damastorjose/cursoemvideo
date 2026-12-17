# A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta
# e mostre sua categoria, de acordo com a idade:
#– Até 9 anos: MIRIM
#– Até 14 anos: INFANTIL
#– Até 19 anos: JÚNIOR
#– Até 25 anos: SÊNIOR
#– Acima de 25 anos: MASTER

from datetime import date
anonasc = int(input('Informe o ano do seu nascimento: '))
hoje = date.today().year
idade = hoje - anonasc

print(f'Você tem {idade} anos.')

if idade <= 9:
    print(f'Categoria: MIRIM')
elif 9 < idade <= 14:
    print(f'Categoria: INFANTIL')
elif 14 < idade <= 19:
    print(f'Categoria: JÚNIOR')
elif 19 < idade <= 25:
    print(f'Categoria: SÊNIOR')
elif idade > 25:
    print(f'Categoria: MASTER')
