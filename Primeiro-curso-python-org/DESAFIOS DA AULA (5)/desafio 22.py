# Calcula seno, cosseno e tangente de um ângulo.
import math

def calcular_trigonometria():
    print("=" * 40)
    print("   CALCULADORA TRIGONOMÉTRICA")
    print("=" * 40)

    angulo = float(input("\nDigite o ângulo (em graus): "))

    angulo_rad = math.radians(angulo)

    seno = math.sin(angulo_rad)
    cosseno = math.cos(angulo_rad)

    print(f"\nResultados para {angulo}°:")
    print("-" * 40)
    print(f"  Seno:     {seno:.6f}")
    print(f"  Cosseno:  {cosseno:.6f}")

    if math.isclose(cosseno, 0, abs_tol=1e-10):
        print(f"  Tangente: indefinida (ângulo de {angulo}° não possui tangente)")
    else:
        tangente = math.tan(angulo_rad)
        print(f"  Tangente: {tangente:.6f}")

    print("=" * 40)

calcular_trigonometria()
