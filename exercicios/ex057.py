#  Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores ‘M’ ou ‘F’.
#  Caso esteja errado, peça a digitação novamente até ter um valor correto. Validação de banco de dados.

sexo = str(input('Digite seu sexo [ m ou f]: ')).strip().upper()

while sexo != 'M' and sexo != 'F': #enquanto nao for M e F
    sexo = str(input('Opção inválida. Tente novamente [m ou f]: ')).strip().upper()

print(f'Sexo {sexo} registrado.') #se for M ou F ele já registra
