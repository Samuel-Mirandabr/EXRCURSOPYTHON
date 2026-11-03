# Verifica condições básicas para a pessoa poder doar sangue.
def descobrir():
    idade = int(input("\nQual a sua idade: "))
    print(idade)

    if idade < 19 or idade > 69:
        print("Infeslizmente, você não está apto para doas sangue")
    else:
        peso = float(input("\nQual o seu peso: "))
        print(peso)

        if peso < 50.0:
            print("\nInfeslizmente, você não está apto para doas sangue")
        else:
            alcool = input("\nVocê bebeu álcool nas últimas 12 horas (s/n): ").strip().lower()
            print(alcool)

            if alcool == 's':
                print("\nInfeslizmente, você não está apto para doas sangue")
            else:
                tatuagem = input("\nVocê fez alguma tatuagem no último ano (s/n): ").strip().lower()
                print(tatuagem)

                if tatuagem == 's':
                    print("\nInfeslizmente, você não está apto para doas sangue")
                else:
                    print("Parabéns! Você pode doar sangue!")

descobrir()
