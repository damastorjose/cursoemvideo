def leiaint(mensagem):
    while True:
        try:                                                     #tente fazer isso
            m = int(input(mensagem))
        except (ValueError, TypeError):                          #se der problema, faça isso
            print('Tente novamente! Digite um número inteiro:')
            continue                                            #pra ficar voltando pro While até acertar
        else:                                                   #se não der problema faça isso
            return m

def linha(tamanho = 42):
    return '—' * tamanho

def cabecalho(mensagem):
    print(linha())
    print(f'{mensagem.center(42)}')
    print(linha())

def menu(l):
    cabecalho('MENU PRINCIPAL')
    c = 1
    for item in l:
        print(f'{c} - {item}')
        c += 1
    print(linha())
    opcao = leiaint('Opção: ')
    return opcao

