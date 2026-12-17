try:
    a = int(input('Numerador : '))
    b = int(input('Denominador: '))
    div = a / b

except (ValueError, TypeError): #caso o usuário escreva por extenso
    print('Você digitou dados não permitidos.')

except ZeroDivisionError: #caso o usuário dividir por 0
    print('Não podemos dividir por zero.')

except KeyboardInterrupt:
    print('O usuário deixou os dados em branco.')

else:
    print(f'O resultado é {div}.')

finally:
    print('Obrigado! Volte sempre!')