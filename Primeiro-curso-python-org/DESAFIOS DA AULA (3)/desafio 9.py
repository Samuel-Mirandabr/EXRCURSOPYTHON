# Calcula o preço do aluguel de um carro por dias e quilômetros.
dias_alugados = int(input('Quantos dias seu carro ficou alugado?:'))
km_rodados = float(input('Quantos km seu carro percorreu?:'))
pagar = (dias_alugados * 60) + (km_rodados * 0.15)
print(f"\n{'-' * 40}")
print (f'O total a pagar é R${pagar:.2f}')
print(f"{'-' * 40}")
