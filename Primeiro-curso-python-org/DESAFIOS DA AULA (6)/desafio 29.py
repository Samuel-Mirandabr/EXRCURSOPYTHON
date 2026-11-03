# Verifica se um número é par ou ímpar.
numero = int(input("Digite um número: "))
descobrir = numero % 2
if descobrir == 0:
    print(f"Esse número é PAR")
else:
    print("Esse número é IMPAR")
