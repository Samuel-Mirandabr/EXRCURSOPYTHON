# Calcula o custo de um terreno pela área e pelo preço por metro quadrado.
largura = float(input("Qual a larguta do terreno (em metros): "))
comprimento = float(input("Qual o comprimento do terreno (em metros): "))

custo = (largura * comprimento) * 850

print("Sabendo que o preço do m² é R$850")
print(f"Seu terreno com largura de {largura} metros e comprimento de {comprimento} metros")
print(f"Custará R${custo}")
