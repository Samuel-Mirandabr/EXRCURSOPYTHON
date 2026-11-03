# Analisa um nome completo e informa letras e primeiro nome.
nome = str(input('Digite seu nome completo: ')).strip()
print('Analisando seu nome...')
print(f'Ele em maiúsculo fica: {nome.upper()}')
print(f'Ele em minúsculo fica: {nome.lower()}')
total_letras = len(nome) - nome.count(' ')
print(f'Seu nome ao todo tem {total_letras} letras')
separa = nome.split()
print(f'Seu primeiro nome é {separa[0]}, e ele tem {len(separa[0])} letras')
