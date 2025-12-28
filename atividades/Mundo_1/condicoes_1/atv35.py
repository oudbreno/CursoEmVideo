a = float(input('Digite o tamanho da reta: '))
b = float(input('Digite o tamanho da reta: '))
c = float(input('Digite o tamanho da reta: '))

if a < b+c and b < a+c and c < a+b:
    print(f'Você tem um triangulo!!!!!')
else:
    print(f'Você não tem um triangulo')