"""
Modelización Informacional · Taller Final · Grupo 1
Parte 2: Recurrencias homogéneas — Reconstruir modelos de carga (BosqueExpress)

Ejecución:
    python3 parte2.py
"""


def iterar(coefs: list[int], iniciales: list[int], n: int) -> int:
    """Calcula el término n-ésimo de una recurrencia lineal homogénea de orden k.

    Parámetros:
        coefs: lista [c_1, c_2, ..., c_k] tal que a_n = c_1*a_{n-1} + ... + c_k*a_{n-k}.
        iniciales: lista [a_0, a_1, ..., a_{k-1}] con las condiciones iniciales.
        n: índice del término a calcular (n >= 0).
    """
    if n < 0:
        raise ValueError("El índice n debe ser mayor o igual a 0.")
    orden = len(coefs)
    if len(iniciales) != orden:
        raise ValueError("La cantidad de coeficientes debe coincidir con la de valores iniciales.")

    if n < orden:
        return iniciales[n]

    ventana = list(iniciales)
    for _ in range(orden, n + 1):
        siguiente = sum(c * val for c, val in zip(coefs, reversed(ventana)))
        ventana.pop(0)
        ventana.append(siguiente)
    return ventana[-1]


def reconstruir_cramer(datos: list[int]) -> tuple[int, int]:
    """Reconstruye (c_1, c_2) para q_n = c_1*q_{n-1} + c_2*q_{n-2} usando la regla de Cramer.

    Recibe cuatro datos [q_0, q_1, q_2, q_3] y plantea el sistema 2x2:
        q_1 * c_1 + q_0 * c_2 = q_2   (para n = 2)
        q_2 * c_1 + q_1 * c_2 = q_3   (para n = 3)
    """
    if len(datos) != 4:
        raise ValueError("Se requieren exactamente cuatro datos [q_0, q_1, q_2, q_3].")

    q0, q1, q2, q3 = datos
    det = q1 * q1 - q0 * q2
    if det == 0:
        raise ValueError("El determinante es 0; el sistema no tiene solución única.")

    det_1 = q2 * q1 - q0 * q3
    det_2 = q1 * q3 - q2 * q2

    if det_1 % det != 0 or det_2 % det != 0:
        raise ValueError("Los coeficientes reconstruidos no son enteros exactos.")

    return det_1 // det, det_2 // det


def cola_formula(n: int) -> int:
    """Fórmula cerrada de la cola de pedidos: q_n = (2 + n) * 4^n."""
    if n < 0:
        raise ValueError("El índice n debe ser mayor o igual a 0.")
    return (2 + n) * (4 ** n)


def replicas_formula(n: int) -> int:
    """Fórmula cerrada de las réplicas de fotos: b_n = 2^n + 1 + (-1)^n."""
    if n < 0:
        raise ValueError("El índice n debe ser mayor o igual a 0.")
    return (2 ** n) + 1 + ((-1) ** n)


def verificar(n_max: int = 30) -> bool:
    """Compara cada fórmula cerrada contra la iteración para n = 0, ..., n_max.

    Imprime la tabla de verificación y retorna True si todos los términos coinciden.
    """
    datos_cola = [2, 12, 64, 320]
    c1, c2 = reconstruir_cramer(datos_cola)
    coefs_cola = [c1, c2]
    iniciales_cola = [datos_cola[0], datos_cola[1]]

    coefs_replicas = [2, 1, -2]
    iniciales_replicas = [3, 2, 6]

    print(f"Coeficientes reconstruidos por Cramer: c_1 = {c1}, c_2 = {c2}")
    print(f"Recurrencia cola: q_n = {c1}*q_(n-1) + ({c2})*q_(n-2)\n")

    encabezado = (
        f"{'n':>3} | {'q_n (iter)':>22} | {'q_n (form)':>22} | {'OK q':>4} | "
        f"{'b_n (iter)':>12} | {'b_n (form)':>12} | {'OK b':>4}"
    )
    print(encabezado)
    print("-" * len(encabezado))

    todo_ok = True
    for n in range(n_max + 1):
        q_it = iterar(coefs_cola, iniciales_cola, n)
        q_fo = cola_formula(n)
        ok_q = q_it == q_fo

        b_it = iterar(coefs_replicas, iniciales_replicas, n)
        b_fo = replicas_formula(n)
        ok_b = b_it == b_fo

        todo_ok = todo_ok and ok_q and ok_b
        print(
            f"{n:>3} | {q_it:>22} | {q_fo:>22} | {str(ok_q):>4} | "
            f"{b_it:>12} | {b_fo:>12} | {str(ok_b):>4}"
        )

    return todo_ok


def main() -> None:
    """Ejecuta la verificación completa de la Parte 2 e imprime las predicciones clave."""
    print("=== PARTE 2: RECONSTRUIR MODELOS DE CARGA (BOSQUEEXPRESS) ===\n")
    todo_ok = verificar(30)

    print("\n--- Predicciones solicitadas ---")
    print(f"q_4  (iteración): {iterar([8, -16], [2, 12], 4):>12} | (fórmula): {cola_formula(4):>12}")
    print(f"q_10 (iteración): {iterar([8, -16], [2, 12], 10):>12} | (fórmula): {cola_formula(10):>12}")
    print(f"b_12 (iteración): {iterar([2, 1, -2], [3, 2, 6], 12):>12} | (fórmula): {replicas_formula(12):>12}")
    print(f"\nVerificación global 0 <= n <= 30: {'EXACTA' if todo_ok else 'FALLÓ'}")


if __name__ == "__main__":
    main()
