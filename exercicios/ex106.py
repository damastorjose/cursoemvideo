# Faça um mini-sistema que utilize o Interactive Help do Python. O usuário vai digitar o comando
# e o manual vai aparecer. Quando o usuário digitar a palavra ‘FIM’, o programa se encerrará.

def ajuda(cmd):
    print('~' * 42)
    print(f"  Acessando o manual do comando '{cmd}'...")
    print('~' * 42)
    help(cmd)

while True:
    print('=' * 32)
    print(f'    SISTEMA DE AJUDA PyHELP')
    print('=' * 32)
    comando = str(input(' Função ou Biblioteca: ')).strip() #se botar upper() aqui ele
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
print('ENCERRADO.')
