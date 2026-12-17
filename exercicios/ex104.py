# Crie um programa que tenha a função leiaInt(), que vai funcionar de forma semelhante
# a função input() do Python, só que fazendo a validação para aceitar apenas um valor numérico.
# Ex: n = leiaInt(‘Digite um n: ‘)

def leiaint(mensagem):
    while True:
        entrada = input(mensagem).strip()
        try:
            i = int(entrada)
            return i
        except ValueError:
            print("ERRO! Digite um número inteiro válido.")



# Programa principal
n = leiaint("Digite um número: ")
print(f"Você acabou de digitar o número {n}.")
