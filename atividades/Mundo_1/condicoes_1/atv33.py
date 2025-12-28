n1 = float(input('Digite um numero: '))
n2 = float(input('Digite um numero: '))
n3 = float(input('Digite um numero: '))

if n1 > n2 and n1>n3:
    print(f'{n1} é o maior numero')
elif n2>n1 and n2>n3:
    print(f'{n2} é o maior numero')
elif n3>n1 and n3>n2:
    print(f'{n3} é o maior numero')

if n1 < n2 and n1<n3:
    print(f'{n1} é o menor numero')
elif n2<n1 and n2<n3:
    print(f'{n2} é o menor numero')
elif n3<n1 and n3<n2:
    print(f'{n3} é o menor numero')