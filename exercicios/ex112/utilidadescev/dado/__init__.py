def leiadinheiro(mensagem):
    valido = False
    while not valido:
        entrada = str(input(mensagem)).replace(',','.').strip()
        if entrada.isalpha() or entrada == '':
            print(f'Erro! "{entrada}" é um preço inválido!')
        else:
            valido = True
            return float(entrada)