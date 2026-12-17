# Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa,
# mostre: a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.

soma_idade = 0
media_idade = 0
maior_idade_masc = 0
nome_velho = ''
tot_mulher = 0

for p in range(1, 5):
    print(f'---- {p}° pessoa ----')
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo (M ou F): ')).strip().upper()

    soma_idade += idade

    if p == 1 and sexo == 'M':
        maior_idade_masc = idade
        nome_velho = nome

    if sexo == 'M' and idade > maior_idade_masc:
        maior_idade_masc = idade
        nome_velho = nome

    if sexo == 'F' and idade < 20:
        tot_mulher += 1

media_idade = int(soma_idade / 4)

print(f'A média de idade é {media_idade}.')
print(f'O homem mais velho tem {maior_idade_masc} e seu nome é {nome_velho}')
print(f'Temos {tot_mulher} menores de 20 anos.')
