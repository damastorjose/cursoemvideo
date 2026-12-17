#  Crie um programa que leia nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um
#  dicionário e todos os dicionários em uma lista. No final, mostre: A) Quantas pessoas foram cadastradas
#  B) A média de idade C) Uma lista com as mulheres D) Uma lista de pessoas com idade acima da média.

dados = dict()
cadastro = list()
soma_idades = 0

while True:
    dados['nome'] = str(input('Nome: ')).strip()
    while True:
        dados['sexo'] = str(input('Sexo [ M/F ]: ')).strip().upper()
        if dados['sexo'] in 'MF':
            break
        print('Erro! Digite apenas M ou F.')
    dados['idade'] = int(input('Idade: '))
    soma_idades += dados['idade']
    cadastro.append(dados.copy())

    while True:
        opcao = str(input('Deseja continuar? [ S/N ] ')).strip().upper()
        if opcao in 'SN':
            break
        print('Erro! Digite apenas S ou N.')
    if opcao == 'N':
        break

media = soma_idades / len(cadastro) if cadastro else 0

print('-' * 40)
print(f'A) Ao todo temos {len(cadastro)} pessoas cadastradas.')
print(f'B) A média de idade é de {media:.2f} anos.')

print('C) As mulheres cadastradas foram: ', end='')
for pessoa in cadastro:
    if pessoa['sexo'] == 'F':
        print(f"{pessoa['nome']} ", end='')
print()

print('D) Lista das pessoas que estão acima da média:')
for pessoa in cadastro:
    if pessoa['idade'] > media:
        print(f"   nome = {pessoa['nome']}; sexo = {pessoa['sexo']}; idade = {pessoa['idade']}")
print('<< ENCERRADO >>')
