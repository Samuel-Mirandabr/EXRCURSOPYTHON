# Faz três perguntas de verdadeiro ou falso e mostra as respostas.
print("O Brasil é o mais populacional do mundo")
resposta1 = input("Sua resposta (F/V): ").strip().lower()

print(" 2 + 2 x 2 = 6")
resposta2 = input("Sua resposta (F/V): ").strip().lower()

print("O Lula é o melhor presidente")
resposta3 = input("Sua resposta (F/V): ").strip().lower()

if resposta1 == 'f':
    resposta1 = "Falso"

else:
    resposta1 = "Verdadeiro"

if resposta2 == 'f':
    resposta2 = "Falso"

else:
    resposta2 = "Verdadeiro"

if resposta3 == 'f':
    resposta3 = "Falso"

else:
    resposta3 = "Verdadeiro"

print("Gabarito: Falso, Verdadeiro, Falso")
print("Suas respostas:")
print(f"1 - {resposta1}")
print(f"2 - {resposta2}")
print(f"3 - {resposta3}")
