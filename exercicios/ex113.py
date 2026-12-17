# Reescreva a função leiaInt() que fizemos no desafio 104, incluindo agora a possibilidade da digitação de um número
# de tipo inválido. Aproveite e crie também uma função leiaFloat() com a mesma funcionalidade.

def leiaint(mensagem):
    while True:
        try:                                                     #tente fazer isso
            m = int(input(mensagem))
        except (ValueError, TypeError):                          #se der problema, faça isso
            print('Tente novamente! Digite um número inteiro:')
            continue                                            #pra ficar voltando pro While até acertar
        else:                                                   #se não der problema faça isso
            return m

def leiafloat(mensagem):
    while True:
        try:                                                     #tente fazer isso
            m = float(input(mensagem))
        except (ValueError, TypeError):                          #se der problema, faça isso
            print('Tente novamente! Digite um número inteiro:')
            continue                                            #pra ficar voltando pro While até acertar
        else:                                                   #se não der problema faça isso
            return m

real = leiafloat('Digite um número real: ')
inteiro = leiaint('Digite um número inteiro: ')
print(f'O valor inteiro foi {inteiro} ee o real {real}.')