# Crie uma função para dobrar o valor de uma lista com 5 números. No final mostre a lista dobrada.
# __-__-__- Exercicios inventado __-__-__-

def dobra(l): #DECLARA A FUNCAO "DOBRA" e a variavel
    pos = 0
    while pos < len(l):
        l[pos] *= 2
        pos += 1

numeros = [1, 2, 3, 4, 5]
dobra(numeros)
print(numeros)
