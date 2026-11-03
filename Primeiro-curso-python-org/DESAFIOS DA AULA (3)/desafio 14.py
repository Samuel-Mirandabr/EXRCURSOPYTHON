# Arredonda um número real para baixo.
preço = float(input('Qual o preço do seu produto?:'))
desconto = preço * (5 / 100)
preço_desconto = preço - desconto
print(f"\n{'=' * 40}")
print (f'Seu produtoo que custava R${preço:.2f}, com desconto de 5%, agora custa R${preço_desconto:.2f} ')
print(f"{'=' * 40}")
