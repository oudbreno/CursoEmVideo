import random

a1 = str(input('Digite o nome do grupo:'))
a2 = str(input('Digite o nome do grupo:'))
a3 = str(input('Digite o nome do grupo:'))
a4 = str(input('Digite o nome do grupo:'))

grupos = [a1,a2,a3,a4]

random.shuffle(grupos)

print('A ordem de apresentação ficou {}'.format(grupos))