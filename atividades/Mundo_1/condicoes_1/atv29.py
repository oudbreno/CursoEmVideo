km_h = float(input('Qual sua velocidade atual: '))
multa = (km_h-80)*7

if km_h > 80:
    print(f'Voce utrapassou o limite de velocidade de 80km/h e tera que pagar R${multa} de multa')
else:
    print(f'Continue assim!!')