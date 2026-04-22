def sistema_votação():

    votosA = 0
    votosB = 0
    votos_brancos = 0

    print("----INICIO DA VOTAÇÃO----")

    for i in range(1, 6):
        print("Aluno ", i, "Digite seu voto: ")
        print(" 1 - Candidato A")
        print(" 2 - Candidato B")
        print(" 0 - Voto branco")
        voto = int(input("Seu voto: "))
        while voto < 0 or voto > 2:
            voto = int(input("Voto inválido! Digite 1, 2 ou 0: "))

        if voto == 1:
            votosA += 1
            print("Voto para o candidato A registrado!")

        elif voto == 2:
            votosB += 1
            print("Voto para o candidato B registrado!")

        else:
            votos_brancos += 1
            print("Voto branco registrado!")

    print("====RESULTADO====")
    print(f"Candidato A : {votosA} voto(s)")
    print(f"Candidato B : {votosB} voto(s)")
    print(f"Votos brancos: {votos_brancos} votos(s)")
    print("-----------RESULTADO-----------")

    if votosA > votosB:
        print("VENCERDOR: Candidata A!")

    elif votosB > votosA:
        print("VENCEDOR: Candidata B")

    else:
        print("EMPATE ENTRE OS CANDIDATOS!")

sistema_votação()        