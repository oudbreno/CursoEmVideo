import math
cateto_a = float(input('Digite o valor do cateto adjacente:'))
cateto_o = float(input('Digite o valor do cateto oposto:'))

h = math.hypot(cateto_a,cateto_o)

print('O valor da hipotenusa é {}'.format(h))
