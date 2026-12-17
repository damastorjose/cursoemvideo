def leiaint(mensagem):
    ok = False
    valor = 0
    while True:
        n = str(input(mensagem))
        if n.isnumeric():
            valor = int(n)
            ok = True
        else:
            print('ERRO! Digite um número inteiro.')
        if ok == True:
            break
    return valor

num = leiaint('Digite um número: ')
print(num)
