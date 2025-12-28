import random

a1 = str(input('Digite o nome do aluno:'))
a2 = str(input('Digite o nome do aluno:'))
a3 = str(input('Digite o nome do aluno:'))
a4 = str(input('Digite o nome do aluno:'))

alunos = [a1,a2,a3,a4]

sorteado = random.choice(alunos)

print('O aluno sorteado foi {}'.format(sorteado))

