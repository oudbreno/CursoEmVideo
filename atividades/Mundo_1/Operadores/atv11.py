l = float(input('Digite a largura da sua parede:'))
a = float(input('Digite a altura da sua parede:'))

area = l*a
litros_gastos = area/2

print('a área da parede é {}m² e a quantidade de tinta que você precisa são {}L'.format(area,litros_gastos))