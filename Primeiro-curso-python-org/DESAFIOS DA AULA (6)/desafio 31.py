# Verifica se um ano é bissexto.
ano = int(input("Informe um ano: "))
if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0):
    print("Esse ano é Bissexto")
else:
    print(f"O ano não é Bissexto")

