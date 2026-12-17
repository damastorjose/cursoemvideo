#Faça um programa que tenha uma função notas() que pode receber várias notas de alunos e
# vai retornar um dicionário com as seguintes informações:
# – Quantidade de notas
# – A maior nota
# – A menor nota
# – A média da turma
# – A situação (opcional)

def notas(*n, situacao = False):
    """
    :param n: número de notas de uma determinado determinada turma de alunos
    :param situacao: diz se o quer que mostre ou não a situação da turma (aprovado, recuperação ou reprovado
    :return: dicionario com as informações da turma
    """
    d = dict() #cria um dicionario
    d['total de notas'] = len(n)
    d['maior nota'] = max(n)
    d['menor nota'] = min(n)
    d['média'] = sum(n) / len(n)
    if situacao:
        if d['média'] >= 7:
            d['situação'] = 'APROVADO!'
        elif 5 <= d['média'] < 7:
            d['situação'] = 'RECUPERAÇÃO!'
        else:
            d['situação'] = 'REPROVADO!'
    return d #retorna o dicionario

print(notas(5.0, 6.0, 8, situacao=True))
