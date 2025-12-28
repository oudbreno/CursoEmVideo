salario = float(input('Digite seu salário:R$'))
desconto1 = 15/100
desconto2 = 10/100

if salario <= 1250.00:
    print(f'O seu salario teve um aumento de R${salario*desconto1} e ficou R${salario+(salario*desconto1)}')
else:
    print(f'O seu salario teve um aumento de R${salario*desconto2} e ficou R${salario+(salario*desconto2)}')