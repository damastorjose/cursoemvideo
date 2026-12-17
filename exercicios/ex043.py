#Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu Índice de Massa Corporal (IMC)
# e mostre seu status, de acordo com a tabela abaixo:
#– IMC abaixo de 18,5: Abaixo do Peso
#– Entre 18,5 e 25: Peso Ideal
#– 25 até 30: Sobrepeso
#– 30 até 40: Obesidade
#– Acima de 40: Obesidade Mórbida

peso = float(input('Diga seu peso: '))
altura = float(input('Diga sua altura'))
imc = peso / (altura ** 2)
print(f'Seu ICM é {imc:.1f}.')

if imc < 18.5:
    print(f'STATUS: abaixo do peso')
elif  imc < 25:
    print(f'STATUS: peso ideal')
elif imc < 30:
    print(f'STATUS: sobrepeso')
elif imc < 40:
    print(f'STATUS: obesidade')
elif imc >= 40:
    print(f'STATUS: abaixo do peso')