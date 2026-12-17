# Modifique as funções que form criadas no desafio 107 para que elas aceitem um parâmetro a mais, informando se o valor
# retornado por elas vai ser ou não formatado pela função moeda(), desenvolvida no desafio 108.

import moeda

preco = float(input('Digite o preço: R$ ')) #tem que colocar com "." com "," não pega
taxa = int(input('Qual a taxa (%): '))

print(f'Aumentando {taxa} % de {moeda.formata(preco)} temos R$ {moeda.aumentar(preco, taxa, True)}')
print(f'Diminuindo {taxa} % de R$ {preco} temos R$ {moeda.diminuir(preco, taxa, True)}')
print(f'O dobro de {moeda.formata(preco) } é R$ {moeda.dobro(preco, True)}')
print(f'A metade de R$ {moeda.formata(preco)} é R$ {moeda.metade(preco, True)}')