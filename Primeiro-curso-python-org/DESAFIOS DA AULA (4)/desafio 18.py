# Conta as ocorrências da letra A e mostra suas posições.
frase = str(input("Digite uma frase: ")).strip().upper()
print(f"A vogal 'A' aparece {frase.count('A')} vezes")
print(f"A vogal 'A' aparece pela primeira vez na {frase.find('A') + 1}ª posição")
print(f"A vogal 'A' aparece pela última vez na {frase.rfind('A') + 1}ª posição")
