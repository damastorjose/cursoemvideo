## Escreva um programa que leia um valor em metro e o exiba convertido e centimetros e milimetros.

valor = float(input('Digite um valor: '))
cent = valor*100
milimetros = valor*1000
print('{} em metros, equivale a {:.0f} cm e {:.0f} mm.'.format(valor, cent, milimetros))
