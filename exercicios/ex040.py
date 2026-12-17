 #Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final,
 # de acordo com a média atingida:
#– Média abaixo de 5.0: REPROVADO
#– Média entre 5.0 e 6.9: RECUPERAÇÃO
#– Média 7.0 ou superior: APROVADO

nota1 = float(input('Nota 1: '))
nota2 = float(input('Nota 1: '))
media = (nota1 + nota2) / 2

print(f'Com nota 1 igual a {nota1:.1f} e nota 2 é {nota2:.1f}, a média fica {media:.1f}.')

if media < 5:
    print(f'Média abaixo de 5.0: REROVADO')
elif 5 <= media < 7:
    print(f'Média entre 5.0 e 6.9: RECUPERAÇÃO')
elif media >= 7:
    print(f'Média 7.0 ou superior')