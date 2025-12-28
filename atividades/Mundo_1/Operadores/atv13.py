salario = float(input('Qual o seu salario:R$'))
q_reajuste = float(input('Quantos poorcento de reajuste você vai ter? '))

porcentagem = q_reajuste/100
aumento = salario*porcentagem
salario_final = salario + aumento

print('seu salario atual é R${},\ndepois do aumento de R${} vai ficar R${}'.format(salario,aumento,salario_final))