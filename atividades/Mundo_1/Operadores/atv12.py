valor = float(input('digite o valor do produto:R$'))
desconto = float(input('Digite o o valor do desconto:'))
porcentagem = desconto/100
valor_desconto = valor*porcentagem
preco_final = valor-valor_desconto

print('O valor inicial do produto é: R${}\n' \
      'após os {} porcento de desconto que do valor é R${}\n' \
      'a sua compra fica em um total de R${}'.format(valor,desconto,valor_desconto,preco_final))