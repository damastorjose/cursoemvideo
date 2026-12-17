## Faça um programa que leia a largura e a altura de uma parede em metros,
# calcule a sua área e a quantidade de tinta
# necessária para pintá-la, sabendo que cada litro
# de tinta pinta uma área de 2 metros quadrados.

largura = float(input('Qual a largura da parede? '))
altura = float(input('Qual a altura da parede? '))
area = largura * altura
tinta = area / 2
#print('Uma parede com {} m de largura, {} m de altura tem {} m² de área. \n'
 #    'Logo, precisa-se de {} L de tinta.'.format(largura, altura, area, tinta))
print(f'Uma parede com {largura} m de largura, {altura} m de altura tem {area} m² de área. \n'
     f'Logo, precisa-se de {tinta} L de tinta.')






