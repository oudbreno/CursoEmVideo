frase = str(input('Digite uma Frase: ')).strip().lower()

print(f'\nA frase repetiu a letra A {frase.count('a')} vezes\nA Primeira aparição da letra A foi na posicao {frase.find('a')}\nE a ultima vez que a letra A aprrece é na posicao {frase.rfind('a')}')