# Soma três preços e calcula o valor com desconto de 20%.
valor1 = int(input("Qual o preço do 1ª produto: R$"))
valor2 = int(input("Qual o preço do 2ª produto: R$"))
valor3 = int(input("Qual o preço do 3ª produto: R$"))

total = valor1 + valor2 + valor3
desconto = total * 0.20
total_desconto = total - desconto

print("=" * 35)
print(f"O total desses produtos é de R${total}")
print(f"Com desconto de {desconto:.0f}%")
print(f"O valor a ser pago é de {total_desconto}")
