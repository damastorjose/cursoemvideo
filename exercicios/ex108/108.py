# Adapte o código do desafio #107, criando uma função adicional chamada formata() que consiga mostrar os números como um valor monetário formatado.

import moeda

preco = float(input('Digite o preço: R$ ')) #tem que colocar com "." com "," não pega
taxa = int(input('Qual a taxa (%): '))

print(f'Aumentando {taxa} % de {moeda.formata(preco)} temos R$ {moeda.formata(moeda.aumentar(preco, taxa))}')
print(f'Diminuindo {taxa} % de R$ {preco} temos R$ {moeda.formata(moeda.diminuir(preco, taxa))}')
print(f'O dobro de {moeda.formata(preco) } é R$ {moeda.formata(moeda.dobro(preco))}')
print(f'A metade de R$ {moeda.formata(preco)} é R$ {moeda.formata(moeda.metade(preco))}')