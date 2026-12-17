
# Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta.
# No final, mostre um boletim contendo a média de cada um e permita que o
# usuário possa mostrar as notas de cada aluno individualmente.

notas = []

while True:
    nome = str(input('Nome: '))
    nota1 = float(input('Nota 1:'))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2
    notas.append([nome,[nota1, nota2], media])

    opcao = str(input('Quer cadastrar mais pessoas? [S/N] ')).upper().strip()
    if opcao == 'N':
        break

print(f'{"No.":<4}{"Nome":<10}{"Média":>8}')

for indice, aluno in enumerate(notas):
    print(f'{indice + 1:<4} {aluno[0]:<10} {aluno[2]:>6}')

while True:
    print()
    busca = int(input('Mostrar notas de qual aluno? (999 interrompe): '))

    if busca == 999:
        print('Finalizando...')
        break

    if 1 <= busca <= len(notas):
        # Subtraímos 1 da busca para acessar o índice real da lista (que começa em 0)
        aluno_escolhido = notas[busca - 1]
        print(f'Notas de {aluno_escolhido[0]} são {aluno_escolhido[1]}')
    else:
        print('Aluno não encontrado! Tente novamente.')
