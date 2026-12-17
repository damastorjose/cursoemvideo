
# Exercício Python 097: Faça um programa que tenha uma função chamada escreva(), que receba um texto qualquer
# como parâmetro e mostre uma mensagem com tamanho adaptável.
# Ex:
# escreva(‘Olá, Mundo!’) Saída:

# ~~~~~~~~~
# Olá, Mundo!
# ~~~~~~~~~

def escreva(m):
    tam = (len(m) + 4)
    print('~' * tam )
    print(f'  {m}')
    print('~' * tam)

mensagem = str(input('Digite uma mensagem: '))
escreva(mensagem)
escrita = str(input('Digite uma mensagem: '))
escreva(escrita)
mensagem2 = str(input('Digite uma mensagem: '))
escreva(mensagem2)
