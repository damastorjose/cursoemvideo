#Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol,
# na ordem de colocação. Depois mostre:
#a) Os 5 primeiros times.
#b) Os últimos 4 colocados.
#c) Times em ordem alfabética.
#d) Em que posição está o time da Chapecoense.

classificacao = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Atlético-PR', 'Bahia', 'Atlético-MG', 'Bragantino'
                 , 'Santos', 'São Paulo', 'Vasco da Gama', 'Botafogo', 'Coritiba', 'Mirassol', 'EC Vitória',
                 'Internacional', 'Corinthians', 'Grêmio', 'Remo', 'Chapecoense')
print(f'CLASSIFICAÇÃO GERAL: {classificacao}')
cinco = classificacao[0:5]
print(cinco)
quatro = classificacao[16:]
print(quatro)
ordem = sorted(classificacao)
print(ordem)
posicao = classificacao.index('Chapecoense')
print(f'{posicao + 1}')

