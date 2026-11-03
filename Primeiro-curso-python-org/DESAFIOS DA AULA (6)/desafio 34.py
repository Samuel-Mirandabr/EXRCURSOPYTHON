# Verifica se três segmentos podem formar um triângulo.
print("Informe três retas: ")
r1 = float(input("1ª reta: "))
r2 = float(input("2ª reta: "))
r3 = float(input("3ª reta: "))
if (r1 + r2 > r3) and (r1 + r3 > r2) and (r3 + r2 > r1):
    print("Elas podem formar um triângulo")
else:
    print("Elas não podem formar um triângulo")
