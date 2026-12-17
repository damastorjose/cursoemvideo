#Melhore o DESAFIO 61, perguntando para o usuário se ele quer mostrar mais alguns termos.
# O programa encerrará quando ele disser que quer mostrar 0 termos.


a0 = int(input('Primeiro termo: '))
razao = int(input('Razão: '))

contador = 1 #contar o numero de termos da pa
mais = 10 #começa simulando que mostra 10 termos
total = 0 #total de termos vistos ate entoa nao vimos nenhum

while mais != 0:
    total += mais #pra começar mostrando 10 termos da pa
    while contador <= total:
        print(f'{a0}', end=' -> ')
        contador+= 1
        a0 += razao #a_n
    print('PAUSE')
    mais = int(input('Quantos termos a mais voce quer mostrar? '))
print(f'FIM')
