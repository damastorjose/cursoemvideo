# Escreva um programa que converta uma temperatura digitada em °C e converta para °F.

temp_cels = float(input('Qual a temperatura em °C? '))
faren = 1.8 * temp_cels + 32
print(f'{temp_cels:.2f} °C equivale a {faren:.2f} F!')
