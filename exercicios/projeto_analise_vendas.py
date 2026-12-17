import math
import random

print('=' * 50)
print(f'{"ANALISADOR DE DESEMPENHO DE VENDAS":^50}')
print('=' * 50)

# 1. Entrada e Manipulação de Strings (Conceitos de Texto)
gerente = str(input('Digite o nome do Gerente responsável: ')).strip().title()
regiao = str(input('Digite a região da campanha (Ex: Norte, Sul): ')).strip().upper()

print(f'\nIniciando análise para a região {regiao} sob comando de {gerente}...')

# 2. Simulação de Dados com o Módulo Random (Simulando uma base de dados)
# Imaginando o valor de vendas de 4 vendedores da equipe
venda_vendedor1 = round(random.uniform(5000.0, 15000.0), 2)
venda_vendedor2 = round(random.uniform(5000.0, 15000.0), 2)
venda_vendedor3 = round(random.uniform(5000.0, 15000.0), 2)
venda_vendedor4 = round(random.uniform(5000.0, 15000.0), 2)

# 3. Operadores Aritméticos e Funções Matemáticas
total_vendas = venda_vendedor1 + venda_vendedor2 + venda_vendedor3 + venda_vendedor4
media_vendas = total_vendas / 4

# Descobrindo o maior e menor valor (Lógica pura do Mundo 1)
maior_venda = venda_vendedor1
if venda_vendedor2 > maior_venda:
    maior_venda = venda_vendedor2
if venda_vendedor3 > maior_venda:
    maior_venda = venda_vendedor3
if venda_vendedor4 > maior_venda:
    maior_venda = venda_vendedor4

menor_venda = venda_vendedor1
if venda_vendedor2 < menor_venda:
    menor_venda = venda_vendedor2
if venda_vendedor3 < menor_venda:
    menor_venda = venda_vendedor3
if venda_vendedor4 < menor_venda:
    menor_venda = venda_vendedor4

# Usando módulo Math para arredondar a média para cima para fins de meta fiscal
media_arredondada = math.ceil(media_vendas)

# 4. Estruturas Condicionais para Insights de Dados
meta_estipulada = 10000.00
if media_vendas >= meta_estipulada:
    status_equipe = "DESEMPENHO EXCELENTE (Meta Atingida)"
elif media_vendas >= 7000:
    status_equipe = "DESEMPENHO MODERADO (Abaixo da Meta)"
else:
    status_equipe = "ALERTA CRÍTICO (Desempenho Insuficiente)"

# 5. Exibição do Relatório Formatado
print('\n' + '-' * 50)
print(f'{"RELATÓRIO FINAL DE ANÁLISE DE DADOS":^50}')
print('-' * 50)
print(f'Vendedor 1: R$ {venda_vendedor1:<10.2f}')
print(f'Vendedor 2: R$ {venda_vendedor2:<10.2f}')
print(f'Vendedor 3: R$ {venda_vendedor3:<10.2f}')
print(f'Vendedor 4: R$ {venda_vendedor4:<10.2f}')
print('-' * 50)
print(f'Faturamento Total:   R$ {total_vendas:.2f}')
print(f'Média de Vendas:     R$ {media_vendas:.2f}')
print(f'Média Arredondada:   R$ {media_arredondada:.2f}')
print(f'Maior Venda Fita:    R$ {maior_venda:.2f}')
print(f'Menor Venda Feita:   R$ {menor_venda:.2f}')
print('-' * 50)
print(f'Status da Região {regiao}: {status_equipe}')
print('=' * 50)