# Verifica se o sobrenome Silva aparece no nome.
nome = str(input("Qual o seu nome completo? ")).strip()
resultado = 'SILVA' in nome.upper()
print(f"Seu nome tem 'Silva'? {resultado}")
