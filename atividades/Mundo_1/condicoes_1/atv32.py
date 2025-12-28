from datetime import date

ano = int(input('Digite um ano qualquer:'))

if ano == 0:
    ano = date.today().year

if ano % 4 == 0 and ano % 100 !=0 or ano % 400 == 0:
    print(f'O ano {ano} e bissexto')
else:
    print('O ano {ano} nao e bissexto')