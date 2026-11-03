# Calcula multa para carros acima do limite de velocidade.
Velocidade = float(input("Qual a velocidade do carro em Km/h? : "))
multa = (Velocidade - 80) * 7
if Velocidade > 80:
    print(f"Você recebeu uma multa no valor de R${multa:.2f}")
else:
    print("Você está dentro do limite de velocidade, continue assim :)")
