nome = str(input('Digite seu nome completo:')).strip()
nome_separado = nome.split()
primeiro_nome = nome_separado[0]
quantidade = len(primeiro_nome)

print(f'Seu nome em maiusculo é {nome.upper()}\nSeu nome em minusculo é {nome.lower()} \nSeu nome tem {len(nome) - nome.count(' ')} letras\nE seu primeiro nome tem {quantidade} letras')