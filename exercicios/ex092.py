#  Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-os (com idade) em um
#  dicionário. Se por acaso a CTPS for diferente de ZERO, o dicionário receberá também o ano de contratação e o salário.
#  Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.

from datetime import date

dados = dict()

dados['nome'] = str(input('Nome: '))
anonasc = int(input('Ano de nascimento: '))
idade = date.today().year - anonasc
dados['idade'] = idade
dados['ctps'] = int(input('Carteira de trabalho: '))

if dados['ctps'] != 0:
    dados['anocontratacao'] = int(input('Ano de contratação: '))
    dados['salario'] = float(input('Salário: R$ '))
    dados['aposentadoria'] = ((dados['anocontratacao'] + 35) - date.today().year) + idade #
for k, v in dados.items():
    print(f' - {k} {v}')
