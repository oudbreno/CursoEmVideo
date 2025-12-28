km = float(input('Qual a distancia da sua viagem? '))

if km <= 200:
    print(f'o preco da sua corrida ficou:R${km*0.50}')
else:
    print(f'O preco da corrida ficou:R${km*0.45}')