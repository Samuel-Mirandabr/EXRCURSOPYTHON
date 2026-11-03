# Mostra a tabuada de um número.
num = int(input("Digite um número para saber sua tabuada: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
