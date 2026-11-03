# Calcula o aumento salarial conforme a faixa de salário.
salario = float(input("Informe seu salário: "))
aumento1 = salario * 0.10
aumento2 = salario * 0.15
if salario > 1250.00:
    print(f"Você terá uma aumento de R${aumento1:.2f}")
else:
    print(f"Você terá um aumento de R${aumento2:.2f}")
