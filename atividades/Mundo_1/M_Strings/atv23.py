num = int(input('Digite um numero de 0 a 9999:'))
u = int(num / 1 % 10)
d = int(num / 10 % 10)
c = int(num / 100 % 10)
m = int(num / 1000 % 10)

print(f'Unidade: {u}\nDezena: {d}\nCentena: {c}\nMilhar: {m}')
