# Crie um programa que mostre na tela todos os números pares que estão no intervalo entre 1 e 50.

#for c in range(1, 51): #aqui ele ta fazendo viagens sem realizar tarefa
#    if c % 2 == 0:
#        print(c)

for c in range(0, 51, 2):  #aqui tem a metade das iterações
    print(c, end=' ')