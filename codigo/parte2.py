"""
Parte 2 · Recurrencias homogéneas · Reconstruir modelos de carga (BosqueExpress)

Cola de pedidos:  q_0=2, q_1=12, q_2=64, q_3=320,  q_n = c1·q_(n-1) + c2·q_(n-2)
                  Cramer: c1 = 8, c2 = -16.  Raíz doble r = 4.
                  q_n = (n + 2)·4^n

Réplicas:         b_n = 2b_(n-1) + b_(n-2) - 2b_(n-3),  b_0=3, b_1=2, b_2=6
                  Raíces 2, 1, -1.
                  b_n = 2^n + 1 + (-1)^n

Ejecución:  python3 parte2.py
"""


def iterar(coefs, iniciales, N):
    """
    Simulación iterativa de a_n = c1·a_(n-1) + c2·a_(n-2) + ... + ck·a_(n-k).
    Empieza con los k valores iniciales y aplica la regla una vez por índice.
    Devuelve la lista [a_0, ..., a_N].
    """
    if N < 0:
        raise ValueError("N debe ser >= 0")
    a = list(iniciales)
    k = len(coefs)
    for n in range(k, N + 1):
        a.append(sum(coefs[j] * a[-1 - j] for j in range(k)))
    return a[:N + 1]


def cramer(a0, a1, a2, a3):
    """
    Reconstruye (c1, c2) de a_n = c1·a_(n-1) + c2·a_(n-2) con cuatro datos.
    Regla para n = 2:  a1·c1 + a0·c2 = a2
    Regla para n = 3:  a2·c1 + a1·c2 = a3
    """
    det = a1 * a1 - a0 * a2            # determinante del sistema
    if det == 0:
        raise ValueError("det = 0: el sistema no tiene solución única")
    det1 = a2 * a1 - a0 * a3           # columna de c1 reemplazada por (a2, a3)
    det2 = a1 * a3 - a2 * a2           # columna de c2 reemplazada por (a2, a3)
    print(f"  det = {det}, det1 = {det1}, det2 = {det2}")
    return det1 // det, det2 // det


def cerrada_q(n):
    """Cola: raíz doble 4  ->  q_n = (A + B·n)·4^n con A = 2, B = 1."""
    return (n + 2) * 4 ** n


def cerrada_b(n):
    """Réplicas: raíces 2, 1, -1  ->  b_n = A·2^n + B·1^n + C·(-1)^n con A = B = C = 1."""
    return 2 ** n + 1 + (-1) ** n


def verificar(nombre, cerrada, coefs, iniciales, N=30):
    """Compara la fórmula cerrada con la iteración para n = 0, ..., N."""
    sim = iterar(coefs, iniciales, N)
    print(f"\n{nombre}")
    print(f" n | {'iteración':>18} | {'fórmula cerrada':>18} | coinciden")
    print("-" * 58)
    todos = True
    for n in range(N + 1):
        ok = sim[n] == cerrada(n)
        todos = todos and ok
        print(f"{n:2d} | {sim[n]:18d} | {cerrada(n):18d} | {'sí' if ok else 'NO'}")
    print("Los", N + 1, "valores coinciden." if todos else "HAY DIFERENCIAS.")
    return todos


def main():
    # a) Reconstruir c1 y c2
    q = [2, 12, 64, 320]
    print("Cola de pedidos: reconstrucción por Cramer")
    c1, c2 = cramer(*q)
    print(f"  c1 = {c1}, c2 = {c2}  ->  q_n = {c1}q_(n-1) - {-c2}q_(n-2)")
    print(f"  Comprobación: {c1}·{q[1]} + ({c2})·{q[0]} = {c1*q[1] + c2*q[0]} (q_2 = {q[2]})")
    print(f"                {c1}·{q[2]} + ({c2})·{q[1]} = {c1*q[2] + c2*q[1]} (q_3 = {q[3]})")

    # b) Predicciones
    sim_q = iterar([c1, c2], q[:2], 10)
    print(f"\n  q_4  = {cerrada_q(4)} (fórmula), {sim_q[4]} (iteración)")
    print(f"  q_10 = {cerrada_q(10)} (fórmula), {sim_q[10]} (iteración)")

    # c) Réplicas: comprobar constantes en las condiciones iniciales
    print("\nRéplicas: A = B = C = 1")
    for n, dato in enumerate([3, 2, 6]):
        print(f"  b_{n} = 2^{n} + 1 + (-1)^{n} = {cerrada_b(n)}  (dato: {dato})")
    sim_b = iterar([2, 1, -2], [3, 2, 6], 12)
    print(f"  b_12 = {cerrada_b(12)} (fórmula), {sim_b[12]} (iteración)")

    # d) Verificación n = 0..30
    verificar("Cola: q_n = (n + 2)·4^n", cerrada_q, [c1, c2], q[:2])
    verificar("Réplicas: b_n = 2^n + 1 + (-1)^n", cerrada_b, [2, 1, -2], [3, 2, 6])

    # e) Crecimiento
    print("\nq_n ∈ Θ(n·4^n),  b_n ∈ Θ(2^n)")
    for n in (10, 20, 30):
        print(f"  n = {n}: q_n / b_n = {cerrada_q(n) / cerrada_b(n):.3e}")


if __name__ == "__main__":
    main()
