# Calcula quanto a pessoa ganha por hora de trabalho.
salario = int(input("Qual o seu salario: R$"))
horas = int(input("Quantas horas você trabalha por mês: "))

salario_hora = (salario / 30) / horas

print(f"Então você ganha R${salario_hora:.2f} por hora")
