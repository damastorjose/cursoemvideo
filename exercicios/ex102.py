# Crie um programa que tenha uma função fatorial() que receba dois parâmetros: o primeiro que indique o número
# a calcular e outro chamado show, que será um valor lógico (opcional) indicando se será mostrado ou não na tela
# o processo de cálculo do fatorial.

from math import factorial

def fatorial(n, show=False):
  """
    -> Calcula o Fatorial de um número.
    :param n: O número a ser calculado.
    :param show: (opcional) Mostrar ou não a conta.
    :return: O valor do Fatorial de um número n.
    """
  if show:
    for c in range(n, 0, -1):
      print(c, end='')
      if c > 1:
        print(' x ', end='')
      else:
        print(' = ', end='')

  return factorial(n)

print(fatorial(5))  # Saída: 120
print(fatorial(5, show=True))  # Saída: 5 x 4 x 3 x 2 x 1 = 120
