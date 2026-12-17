from interface import cabecalho

def arquivoexiste(nomearq):
    try:
        a = open(nomearq, 'rt') #rt = read text, abrir o arquivo no modo texto
        a.close() #fechar o arquivo
    except FileNotFoundError:
        return False #tentei abrir e ele não abrir
    else:
        return True #tentei abrir e ele abriu

def criararquivo(nomearq):
    try:
        a = open(nomearq, 'wt+') #write text e se por acaso nao existir ele cria, o "+" quem cria o arquivo
        a.close()
    except:
        print('Ocorreu um erro para criar o arquivo.')
    else:
        print(f'Arquivo {nomearq} criado com sucesso!')

def lerarquivo (nomearq):
    try:
        a = open(nomearq, 'rt')
    except:
        print('Erro ao ler o arquivo.')
    else:
        cabecalho('PESSOAS CADASTRADAS')
        for linha in a:
            dado = linha.split(',') #vira uma lista
            dado[1] = dado[1].replace('\n', ' ')
            print(f'{dado[0]:<30}{dado[1]:>2} anos')

def cadastrar(nomearq, nome = 'desconhecido', idade = 0):
    try:
        a = open(nomearq, 'at') #append text pra adicionar texto ao arquivo
    except:
        print('Houve erro na abertura do arquivo.')
    else:
        try:
            a.write(f'{nome}, {idade} \n')
        except:
            print('Houve erro na hora de escrever os dados.')
        else:
            print(f'Novo resgistro de {nome} adicionado.')

