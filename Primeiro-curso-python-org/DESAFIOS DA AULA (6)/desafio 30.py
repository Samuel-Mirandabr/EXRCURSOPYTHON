# Calcula o preço de uma viagem conforme a distância.
kilometros = float(input("Quantos kilometros tem sua viagem: "))
preço1 = kilometros * 0.50
preço2 = kilometros * 0.45
if kilometros <= 200:
    print(f"Sua viagem custára R${preço1}")
else:
    print(f"Sia viagem custára R${preço2}")
