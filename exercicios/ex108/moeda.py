def aumentar(m, taxa):
    aum = m + (m * taxa / 100)
    return aum

def diminuir(m, taxa):
    dim = m - (m * taxa / 100)
    return dim

def dobro(m):
    dob = m * 2
    return dob

def metade(m):
    met = m / 2
    return met

def formata(m= 0, cifra = 'R$'):
    return f'{cifra} {m:.2f}'.replace('.', ',')