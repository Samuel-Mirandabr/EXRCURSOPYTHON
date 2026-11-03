# Mostra o maior de três números.
n1 = (int(input("Digite um número: ")))
n2 = (int(input("Digite outro número: ")))
n3 = (int(input("Digite mais um número: ")))
maior = n1
if n2 > n1:
    maior = n2
if n3 > n1:
    maior = n3
print(f"O maior número entre eles é {maior}")
