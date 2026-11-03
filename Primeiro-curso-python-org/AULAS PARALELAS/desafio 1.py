# Calcula a média de quatro notas, valida os valores e informa a situação do aluno.
def calcular_media(notas):
    return sum(notas) / len(notas)
def obter_notas():
    notas = []
    for i in range(1, 5):
        while True:
            try:
                nota = float(input(f'Digite a {i}ª nota (0-10): '))
                if 0 <= nota <= 10:
                    notas.append(nota)
                    break
                else:
                    print('❌ Nota deve estar entre 0 e 10!')
            except ValueError:
                print('❌ Digite um número válido!')
    return notas
def obter_situacao(media):
    if media >= 7.0:
        return "✅ APROVADO"
    elif media >= 5.0:
        return "⚠️  RECUPERAÇÃO"
    else:
        return "❌ REPROVADO"
def main():
    print("📚 CALCULADORA DE MÉDIA ESCOLAR")
    print("=" * 35)
    notas = obter_notas()
    media = calcular_media(notas)
    print("\n" + "=" * 35)
    print(f"📊 Notas: {notas}")
    print(f"📈 Média: {media:.2f}")
    print(f"🎯 Situação: {obter_situacao(media)}")
if __name__ == "__main__":
    main()
    
