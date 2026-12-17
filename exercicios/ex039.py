#  Faça um programa que leia o ano de um jovem e informe, de acordo com a sua idade, se ele ainda vai se
#  alistar ao serviço militar, se é a hora exata de se alistar ou se já passou do tempo do alistamento.
#  Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

from datetime import date

anonasc = int(input('Em que ano você nasceu? '))
hoje = date.today().year
idade = hoje - anonasc

if idade < 18:

    tempo = 18 - idade #tempo que falta para se alistar
    print(f'Você ainda vai se alistar ao serviço militar. Faltam {tempo} anos.')
    anoalistamento = hoje + tempo #o ano que vai se alistar
    print(f'Você se alistará em {anoalistamento}')

elif idade == 18:

    print(f'É a hora exata de se alistar!')

elif idade > 18:

    tempo = idade - 18 #tempo que falta para se alistar
    print(f'Já passaram {tempo} anos do prazo de se alistar.')
    anoalistamento = hoje - tempo #o ano que era pra ter se alistado
    print(f'Você deveria ter se alistado em: {anoalistamento} ')
