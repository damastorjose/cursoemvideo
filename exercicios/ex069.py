#  Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada,
#  o programa deverá perguntar se o usuário quer ou não continuar. No final, mostre:
# A) quantas pessoas tem mais de 18 anos.
# B) quantos homens foram cadastrados.
# C) quantas mulheres tem menos de 20 anos.

somaidade = homens = mulheres = 0

while True:

    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo [ F/M ]: ')).strip().upper()[0]

    if idade >= 18:
        somaidade += 1
    if sexo == 'M':
        homens += 1
    if idade < 20 and sexo == 'F':
        mulheres += 1

    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar [ S/N ]? ')).strip().upper()[0]

    if continuar == 'N':
        break

print(f'Total de pessoas com mais de 18 anos: {somaidade}.')
print(f'Quantidade de homens cadastrados: {homens}.')
print(f'Mulheres com menos de 20 anos: {mulheres}')
