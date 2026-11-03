# Realiza operações de soma, subtração, multiplicação ou divisão.
numero_um = int(input("Digite um número: "))
descobrir_ope = input("Digite a operação que deseja realizar: +, -, *, /: ")
if descobrir_ope == "+":
    numero_dois = int(input("Digite outro número: "))
    resultado = numero_um + numero_dois
    print(f"O resultado da soma é: {resultado}")
elif descobrir_ope == "-":
    numero_dois = int(input("Digite outro número: "))
    resultado = numero_um - numero_dois
    print(f"O resultado da subtração é: {resultado}")
elif descobrir_ope == "*":
    numero_dois = int(input("Digite outro número: "))
    resultado = numero_um * numero_dois
    print(f"O resultado da multiplicação é: {resultado}")
elif descobrir_ope == "/":
    numero_dois = int(input("Digite outro número: "))
    resultado = numero_um / numero_dois
    print(f"O resultado da divisão é: {resultado}")
