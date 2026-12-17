# Crie um programa que gerencie o aproveitamento de um jogador de futebol. O programa vai ler o nome do
# jogador e quantas partidas ele jogou. Depois vai ler a quantidade de gols feitos em cada partida.
# No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato.

jogador = dict()
totgol = list()

jogador['nome'] = str(input('Nome: '))
jogador['partidas'] = int(input(f'Quantas partidas {jogador['nome']} fez? '))

for p in range(1, jogador['partidas'] + 1):
    totgol.append(int(input(f'Quantos gols fez na partida {p}? ')))

jogador['gols'] = totgol[:]
jogador['total'] = sum(totgol)

for k, v in jogador.items():
    print(f' - {k} {v}')

print(f'O jogador {jogador["nome"]} jogou {len(jogador["gols"])} partidas.')
for i, v in enumerate(jogador['gols']):
    print(f'    => Na partida {i + 1}, fez {v} gols.')
print(f'Foi um total de {jogador["total"]} gols.')

