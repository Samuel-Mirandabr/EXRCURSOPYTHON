# Calcula o novo salário após um aumento percentual.
def descobrir_salario():

    salario = int(input("Qual o seu salário: "))
    aumento = int(input("Qual o aumento desse salário em %: "))

    salario_aumento = salario * (aumento / 100)
    salario_novo = salario + salario_aumento

    print(f"O seu salário de R${salario} com aumento de {aumento}%")
    print(f"Agora é de R${salario_novo:.2f}")
    
descobrir_salario()
