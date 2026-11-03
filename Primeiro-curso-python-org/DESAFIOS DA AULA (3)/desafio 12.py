# Calcula a área de uma parede e a quantidade de tinta necessária.
largura_parede = float(input('Qual a largura da sua parede?:')) 
altura_parede = float(input('Qual a altura da aprede?:'))
area = largura_parede * altura_parede
litro = 2
quantidade = area / litro
print(f"\n{'=' * 40}")
print(' ')
print(f'Sua parede tem a dimenção de {largura_parede:.1f}X{altura_parede:.1f}')
print(f'Sua área é de {area:.2f}m²')
print(f'Para pintar ela, é preciso {quantidade:.2f}L')
print(' ')
print('=' * 40)
