dias = int(input('Quantos dias o cliente ficou com o carro? '))
distancia_percorrida = float(input('Quantos quilometros o cliente percorreu? '))

valor_final = ((dias*60)+(distancia_percorrida*0.15))

print('o valor total a pagar é R${}'.format(valor_final))