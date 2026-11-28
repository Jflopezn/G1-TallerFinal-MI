"""
Parte 1 · Recurrencias homogéneas · Planes de ruta de reparto (BosqueExpress)

Recurrencia:  a_n = 2·a_(n-1) + 3·a_(n-2),  n >= 2,  con a_0 = 1, a_1 = 2
Fórmula:      a_n = (3^(n+1) + (-1)^n) / 4

Se siguen los dos caminos vistos en clase:
  1. Expansión / simulación: construir los términos uno por uno.
  2. Ecuación característica / fórmula cerrada: evaluar a_n directamente.
Además se agrega la recursión directa con contador de llamadas.

Ejecución:  python3 parte1.py
"""

llamadas = 0          # contador global de llamadas de la versión recursiva


def recursiva(n):
    """Versión recursiva directa: aplica la regla tal como está escrita."""
    global llamadas
    llamadas += 1
    if n == 0:
        return 1                       # plan vacío
    if n == 1:
        return 2                       # un tramo de 1 cuadra: 2 modos
    return 2 * recursiva(n - 1) + 3 * recursiva(n - 2)


def iterar(coefs, iniciales, N):
    """
    Simulación iterativa de a_n = c1·a_(n-1) + c2·a_(n-2) + ...
    Empieza con los valores iniciales y aplica la regla una vez por índice.
    Devuelve la lista [a_0, ..., a_N].
    """
    if N < 0:
        raise ValueError("N debe ser >= 0")
    a = list(iniciales)
    k = len(coefs)
    for n in range(k, N + 1):
        a.append(sum(coefs[j] * a[-1 - j] for j in range(k)))
    return a[:N + 1]                   # corta la lista si N < k


def cerrada(n):
    """Fórmula cerrada: a_n = (3^(n+1) + (-1)^n) / 4. Es entera, se usa //."""
    return (3 ** (n + 1) + (-1) ** n) // 4


def planes_de_2_cuadras():
    """Lista explícita de los planes de 2 cuadras para comprobar a_2 = 7."""
    planes = []
    for m1 in ["bicicleta", "patineta"]:                 # 1 cuadra + 1 cuadra
        for m2 in ["bicicleta", "patineta"]:
            planes.append(f"1 cuadra en {m1} + 1 cuadra en {m2}")
    for m in ["moto", "carro", "bicicleta de carga"]:    # un tramo de 2 cuadras
        planes.append(f"2 cuadras en {m}")
    return planes


def main():
    global llamadas
    coefs, iniciales = [2, 3], [1, 2]

    print("Recurrencia: a_n = 2a_(n-1) + 3a_(n-2),  a_0 = 1, a_1 = 2")
    print("Fórmula:     a_n = (3^(n+1) + (-1)^n) / 4\n")

    # b) Expansión de a_2 a a_6
    a = iterar(coefs, iniciales, 6)
    print("Expansión:")
    for n in range(2, 7):
        print(f"  a_{n} = 2({a[n-1]}) + 3({a[n-2]}) = {a[n]}")

    print("\nPlanes de 2 cuadras:")
    for i, plan in enumerate(planes_de_2_cuadras(), 1):
        print(f"  {i}. {plan}")

    # d) Tabla de comparación de los tres caminos
    sim = iterar(coefs, iniciales, 21)
    print("\n n | recursiva  | iteración  | fórmula    | coinciden | a_(n+1)/a_n")
    print("-" * 72)
    for n in range(21):
        r = recursiva(n)
        ok = "sí" if r == sim[n] == cerrada(n) else "NO"
        print(f"{n:2d} | {r:10d} | {sim[n]:10d} | {cerrada(n):10d} | {ok:^9} | "
              f"{sim[n+1] / sim[n]:.6f}")

    # d) Conteo de llamadas de la versión recursiva
    print("\nLlamadas de la versión recursiva:")
    for n in (10, 15, 20):
        llamadas = 0
        recursiva(n)
        print(f"  n = {n:2d}: {llamadas} llamadas")

    # e) Interpretación
    print(f"\nPlanes para 20 cuadras: {cerrada(20)}")


if __name__ == "__main__":
    main()
