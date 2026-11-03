# Adivinha um número aleatório entre zero e cinco.
import random

numero_secreto = random.randint(0, 5)

palpite = int(input("Tente aduvinhar o número que escolhi entre 0 e 5: "))
if palpite == numero_secreto:
    print("PARABÉNS! Você acertou")
else:
    print("KKKKK você errou")
