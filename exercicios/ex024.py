# Crie um programa que leia o nome de uma cidade diga se ela começa ou não com o nome “Santo”.

cidade = input('Diga o nome da cidade que você nasceu: ').strip() #strip() pra caso o usuario erre e coloque espaços
corrija = cidade.capitalize() #caso digite minusculo, leve a primeira palavra para maiusculo
verifique = corrija[0:5] == 'Santo' #verifica se é do jeito que eu quero
print(f'{verifique}')



cidade = input('Diga o nome da cidade que você nasceu: ').strip().capitalize()
print(f'{cidade[0:5] == 'Santo'}')

# no segundo embuti tudo dentro do print!
