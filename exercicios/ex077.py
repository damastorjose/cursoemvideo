# Crie um programa que tenha uma tupla com várias palavras (não usar acentos).
# Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.

palavras = ('Jose', 'Damastor', 'Serafim','Silva', 'Junior')

for palavra in palavras: #percore a tupla inteira
    print(f'\n {palavra}', end = ' ')
    for letra in palavra: #analisa cada levra na palavra
        if letra in 'aeiou': #analisa se cada letra é vogal ou não
            print(f'{letra}', end = '')