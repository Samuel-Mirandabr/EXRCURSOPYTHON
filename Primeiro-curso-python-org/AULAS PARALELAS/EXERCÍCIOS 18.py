votosA = 0
votosB = 0
votos_brancos = 0

def sistema_votação():

    global votosA, votosB, votos_brancos

    print("----INICIO DA VOTAÇÃO----\n")
    print("Digite seu voto: ")
    print(" 1 - Bolsonaro")
    print(" 2 - Lula")
    print(" 0 - Voto branco")

    while True:
        try:
            voto = int(input("Seu voto: "))
            if voto < 0 or voto > 2:
                    print("Número inválido! Digite 0, 1 ou 2")
            else:
                    break
        except ValueError:
                        print("Digite apenas números!")

    if voto == 1:
                votosA += 1
                print("Voto para o Bolsonaro registrado!")

    elif voto == 2:
                votosB += 1
                print("Voto para o Lula registrado!")

    else:
        votos_brancos += 1
        print("Voto branco registrado!")

def matricula():

    def prosseguir_votacao():

        alfebetizado = str(input("Você é Alfabetizado? (s/n): "))
        if alfebetizado == 'n' or alfebetizado == 'N':
            print("Infelizmente você não pode votar")

        else:
            titulo = str(input("Você trouxe seu titulo de eleitor? (s/n): "))
            if titulo == 'n' or titulo == 'N':

                while True:
                        cpf = str(input("informe seu CPF: "))
                        if len(cpf) == 11 and cpf.isdigit():
                            break
                        else:
                            print("CPF inválido!")

                print("Perfeito!")

            else:
                print("Perfeito!")
                
    nome = str(input("Digite seu nome completo: "))

    while True:
        try:
           nascimento = int(input("Didite o ano que você nasceu: "))
           break

        except ValueError:
            print("Nascimento inválido, Digite números!")

    idade = 2026 - nascimento

    if idade < 16:
        print("Infelizmente você não pode votar")
    elif 16 <= idade < 18:
        perguta = str(input("Você fará voto facultativo, deseja votar? (s/n): "))
        if perguta == 'n' or perguta == 'N':
            print("Tudo bem, vejo você nas proxímas eleições.")
        else:
            prosseguir_votacao()
    else:
        prosseguir_votacao()

def resultado():

    global votosA, votosB, votos_brancos
    print("\n====RESULTADO====")
    print(f"Bolsonaro : {votosA} voto(s)")
    print(f"Lula: {votosB} voto(s)")
    print(f"Votos brancos: {votos_brancos} votos(s)")
    print("-----------VENCEDOR-----------\n")

    if votosA > votosB:
        print("VENCERDOR: Bolsonaro!")

    elif votosB > votosA:
        print("VENCEDOR: Lula")

    else:
        print("EMPATE ENTRE OS CANDIDATOS!")

print("Bem vindo as eleições de 2026!")
print("Os candidatos desse ano são Lula e Bolsonaro!")
resposta = input("Você deseja votar? (s/n)")
if resposta == 'n' or resposta == 'N':
    print("Tudo bem, te vejo nas proxímas eleições!")
else:
    print("Ótimo! Vamos dar início a sua matricula!")
    matricula()
votar = input("Matricula feita com sucesso! Deseja votar agora? (s/n): ")
if votar == 'n' or votar == 'N':
     print("Tudo bem, vote mais tarde então")
else:
     sistema_votação()

ver = input("Deseja ver o resultado da votação? (s/n): ")
if ver == 'n' or ver == 'N':
     print("Tudo bem, mostraremos o resultado em outro momento!")
else:
     resultado()