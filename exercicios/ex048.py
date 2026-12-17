# Faça um programa que calcule a soma entre todos os números que são múltiplos de três e
# que se encontram no intervalo de 1 até 500.


soma = 0
contagem = 0
for num in range(1, 501):
    if num % 3 == 0:
        print(num)
        soma += num #soma dos multiplos de 3
        contagem += 1 #conta quantos números são
print(f'A soma de {contagem} números é {soma}.')
