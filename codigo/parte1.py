"""
Modelización Informacional · Taller Final · Grupo 1
Parte 1: Recurrencias homogéneas — Planes de ruta de reparto (BosqueExpress)

Ejecución:
    python3 parte1.py
"""

# Contador global para registrar cuántas invocaciones realiza la función recursiva
llamadas_recursivas = 0


def planes_recursivo(n: int) -> int:
    """Calcula a_n de forma recursiva directa usando a_n = 2*a_{n-1} + 3*a_{n-2}.

    Incrementa el contador global `llamadas_recursivas` en cada llamada.
    Casos base: a_0 = 1 (plan vacío), a_1 = 2 (tramo de 1 cuadra en bici o patineta).
    """
    global llamadas_recursivas
    llamadas_recursivas += 1

    if n < 0:
        raise ValueError("El número de cuadras n debe ser mayor o igual a 0.")
    if n == 0:
        return 1
    if n == 1:
        return 2
    return 2 * planes_recursivo(n - 1) + 3 * planes_recursivo(n - 2)


def contar_llamadas(n: int) -> tuple[int, int]:
    """Reinicia el contador global, ejecuta planes_recursivo(n) y retorna (a_n, llamadas)."""
    global llamadas_recursivas
    llamadas_recursivas = 0
    valor = planes_recursivo(n)
    return valor, llamadas_recursivas


def iterar(coefs: list[int], iniciales: list[int], n: int) -> int:
    """Calcula el término n-ésimo de una recurrencia lineal homogénea de orden k.

    Parámetros:
        coefs: lista [c_1, c_2, ..., c_k] tal que a_n = c_1*a_{n-1} + ... + c_k*a_{n-k}.
        iniciales: lista [a_0, a_1, ..., a_{k-1}] con los casos base.
        n: índice del término a calcular (n >= 0).
    """
    if n < 0:
        raise ValueError("El índice n debe ser mayor o igual a 0.")
    orden = len(coefs)
    if len(iniciales) != orden:
        raise ValueError("La cantidad de coeficientes debe coincidir con la de valores iniciales.")

    if n < orden:
        return iniciales[n]

    # Ventana deslizante con los últimos k términos: [a_{i-1}, a_{i-2}, ..., a_{i-k}]
    # Se mantiene en orden creciente de índice [a_{i-k}, ..., a_{i-1}] para claridad.
    ventana = list(iniciales)
    for _ in range(orden, n + 1):
        # a_actual = c_1 * a_{i-1} + c_2 * a_{i-2} + ... + c_k * a_{i-k}
        siguiente = sum(c * val for c, val in zip(coefs, reversed(ventana)))
        ventana.pop(0)
        ventana.append(siguiente)
    return ventana[-1]


def planes_iterativo(n: int) -> int:
    """Calcula a_n de forma iterativa usando la función general `iterar`."""
    return iterar(coefs=[2, 3], iniciales=[1, 2], n=n)


def planes_formula(n: int) -> int:
    """Calcula a_n mediante la fórmula cerrada entera: (3^(n+1) + (-1)^n) // 4."""
    if n < 0:
        raise ValueError("El número de cuadras n debe ser mayor o igual a 0.")
    return (3 ** (n + 1) + (-1) ** n) // 4


def main() -> None:
    """Ejecuta la verificación completa de la Parte 1 e imprime las tablas del informe."""
    print("=== PARTE 1: PLANES DE RUTA DE REPARTO (BOSQUEEXPRESS) ===\n")
    print(f"{'n':>3} | {'Recursivo':>12} | {'Iterativo':>12} | {'Fórmula':>12} | {'¿Coinciden?':>11} | {'Llamadas rec.':>14}")
    print("-" * 78)

    llamadas_reporte = {}
    for n in range(21):
        val_rec, llamadas = contar_llamadas(n)
        val_ite = planes_iterativo(n)
        val_for = planes_formula(n)
        coinciden = (val_rec == val_ite == val_for)
        print(f"{n:>3} | {val_rec:>12} | {val_ite:>12} | {val_for:>12} | {str(coinciden):>11} | {llamadas:>14}")
        if n in (10, 15, 20):
            llamadas_reporte[n] = (val_for, llamadas)

    print("\n--- Reporte de llamadas recursivas para n = 10, 15 y 20 ---")
    for n, (valor, llamadas) in llamadas_reporte.items():
        print(f"n = {n:>2}: a_{n} = {valor:>10} | llamadas recursivas = {llamadas}")

    print("\n--- Razón a_(n+1) / a_n para los últimos valores ---")
    for n in (5, 10, 15, 19):
        razon = planes_formula(n + 1) / planes_formula(n)
        print(f"a_{n+1} / a_{n} = {razon:.8f}")


if __name__ == "__main__":
    main()
