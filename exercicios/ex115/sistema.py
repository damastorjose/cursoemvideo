import interface
from arquivo import arquivoexiste, criararquivo, lerarquivo, cadastrar
from time import sleep

arq = 'cursoemvideo.txt'

if arquivoexiste(arq):
    print()
else:
    criararquivo(arq) #se não encontrar o arquivo ele vai criar

while True:
    resposta = interface.menu(['VER PESSOAS CADASTRADAS', 'NOVO CADASTRO', 'SAIR DO SISTEMA'])
    if resposta == 1: #ver as pessoas cadastradas
        lerarquivo(arq)

    elif resposta == 2: #cadastrar novas pessoas
        interface.cabecalho('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = interface.leiaint('Idade: ')
        cadastrar(arq, nome, idade)

    elif resposta == 3:
        print('DESLIGANDO O SISTEMA...')
        sleep(2)
        print('DESLIGADO!')
        break
    else:
        print('RESPOSTA INVÁLIDA. ESCOLHA UMA OPÇÃO VÁLIDA.')
