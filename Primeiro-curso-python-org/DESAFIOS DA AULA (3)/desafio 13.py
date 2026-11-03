# Calcula um aumento de 15% no salário.
salario = float(input('Qual o salário do funcionário?:'))
aumento = salario * (15 / 100)
salario_aumento = salario + aumento
print(f"\n{'=' * 40}")
print(f'Esse funcionário que ganhava R${salario:.2f} com 15% de aumento agora ganha R${salario_aumento:.2f}')

