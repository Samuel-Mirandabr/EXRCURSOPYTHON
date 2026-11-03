# Calcula gorjeta e divide a conta entre as pessoas.
def calcular_gorjeta(valor, percentual):
    return valor * (percentual / 100)
def dividir_conta(total, pessoas):
    return total / pessoas
def main():
    print("=" * 35)

    valor = float(input("Qual o valor da conta? "))
    percentual = float(input("Quanto de gorjeta em %? "))
    pessoas = int(input("Quantas pessoas vinheram? "))

    gorjeta = calcular_gorjeta(valor, percentual)
    total = valor + gorjeta
    conta = dividir_conta(total, pessoas)

    print("=" * 35)

    print(f"Valor da conta: R${valor:.2f}")
    print(f"Gorjeta de ({percentual:.0f}%): R${gorjeta:.2f}")
    print(f"Total: R${total:.2f}")
    print(f"Dividido para {pessoas} pessoas: R${conta:.2f} para cada")
if __name__ == "__main__":
    main()
