# Estima quantas pessoas comuns e estudantes embarcaram com base no lucro.
lucro = int(input("Qual o lucro do dia: R$"))
preço = int(input("Qual o preço da passagem nesse dia: "))

passagens = lucro / preço
passagens_estudantes = lucro / (preço / 2)
pessoas = passagens * 0.55
estudantes = passagens_estudantes * 0.45

print(f"Sabendo que o lucro foi de R${lucro}")
print(f"E o preço da passagem foi de {preço}")
print(f"Cerca de {estudantes:.0f} estudantes e {pessoas:.0f} pessoas comuns embarcaram hoje")
