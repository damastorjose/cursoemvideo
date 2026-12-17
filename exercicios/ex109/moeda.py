def aumentar(m, taxa, f = False):
    """"
    :param m: recebe o preço do produto
    :param taxa: taxa aplicada para aumentar ao preço do produto
    :param f: para saber se é para formtara ou não
    :return: retorna o preço após aplicar a taxa, formatado ou não
    """
    aum = m + (m * taxa / 100)
    return aum if f is False else formata(aum)

def diminuir(m, taxa, f = False):
    """
    :param m: recebe o preço do produto
    :param taxa: taxa aplicada para diminuir ao preço do produto
    :param f: para saber se é para formtara ou não
    :return: retorna o preço após aplicar a taxa, formatado ou não
    """
    dim = m - (m * taxa / 100)
    return dim if f is False else formata(dim)

def dobro(m, f = False):
    """
    :param m: recebe o preço do produto
    :param f: para saber se é para formtara ou não
    :return: retorna o preço após aplicar a taxa, formatado ou não
    """
    dob = m * 2
    return dob if f is False else formata(dob)

def metade(m, f = False):
    """
    :param m: recebe o preço do produto
    :param f: para saber se é para formtara ou não
    :return: retorna o preço após aplicar a taxa, formatado ou não
    """
    met = m / 2
    return met if f is False else formata(met)

def formata(m= 0, cifra = 'R$'):
    """
    :param m: recebe o preço do produto
    :param cifra: formata o preço adicionando o cifra do dinheiro do país correspondente
    :return: retorna o preço após aplicar a taxa, formatado ou não
    """
    return f'{cifra} {m:.2f}'.replace('.', ',')