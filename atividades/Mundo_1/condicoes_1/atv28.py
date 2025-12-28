import random

print(f'Advinhe em qual numero de 0 a 5 estou pensando')
numero = int(input('Digite o numero que vc acha que estou pensando: '))
print(f'Processando...')

numero_maq = random.randint(0,5)

if numero == numero_maq:
    print(f'Parabéns Você Acertou!!!!')
else:
    print(f'Você Falhou o numero era {numero_maq}')