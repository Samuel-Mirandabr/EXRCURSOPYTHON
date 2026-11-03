# Verifica se a cidade começa com Santo.
nome_da_cidade = str(input("Qual o nome da sua cidade? ")).strip()
saber_primeiro_nome = nome_da_cidade[:5].upper() == 'SANTO'
print(f"O nome da cidade começa com 'SANTO'? {saber_primeiro_nome}")
