#crie uma função que some todos os valores em uma tupla.

def soma(* numeros):
    s = 0
    for num in numeros:
        s = s + num
    print(f'A soma entre {numeros} é {s}.')

soma(1, 2)
soma(1, 2, 3)
