"""
Taller Final - Parte 6: Cotas O, Omega y Theta (Escalabilidad de procesos)
Grupo 1

Cada función simula un proceso nocturno tal como lo describe el enunciado y
devuelve el número de operaciones elementales que realiza. Luego se comprueban
empíricamente las cotas Theta demostradas en el informe.

Ejecución: python3 parte6.py   (Python 3.10 o superior, solo biblioteca estándar)
"""

import math


# ---------------------------------------------------------------------------
# Procesos R1 a R4
# ---------------------------------------------------------------------------

def r1_auditoria(n: int) -> int:
    """
    R1 - Auditoría: cada uno de los n pedidos se compara con los n pedidos
    (2 operaciones por par), suma 4 operaciones de control y el cierre cuesta 9.
    Costo exacto: T1(n) = 2n^2 + 4n + 9.
    """
    ops = 0
    for _ in range(n):            # cada pedido...
        for _ in range(n):        # ...contra cada pedido
            ops += 2              # 2 operaciones por par
        ops += 4                  # 4 operaciones de control por pedido
    ops += 9                      # cierre fijo
    return ops


def r2_zonificar(n: int) -> int:
    """
    R2 - Zonificar: si n <= 1 cuesta 1 (caso base); si no, hace 1 operación y
    se llama una vez sobre la mitad n // 2.
    Recurrencia: T2(1) = 1, T2(n) = T2(n // 2) + 1.  Para n = 2^k: k + 1.
    """
    if n <= 1:
        return 1                          # caso base
    return 1 + r2_zonificar(n // 2)       # 1 operación + la mitad


def r3_consolidar(n: int) -> int:
    """
    R3 - Consolidar reportes: con un solo reporte no compara nada; si no, parte
    la lista en dos mitades, consolida cada una y las mezcla con n comparaciones.
    Recurrencia: T3(1) = 0, T3(n) = T3(n // 2) + T3(n - n // 2) + n.
    Para n = 2^k: k * 2^k = n log2 n.
    """
    if n <= 1:
        return 0                          # caso base: nada que mezclar
    mitad = n // 2
    return r3_consolidar(mitad) + r3_consolidar(n - mitad) + n


def r4_sincronizar(n: int) -> int:
    """
    R4 - Sincronizar bodegas: para n niveles sincroniza TRES veces el nivel
    n - 1 (una por bodega) y luego hace 2 operaciones de confirmación.
    Recurrencia: T4(0) = 0, T4(n) = 3 T4(n - 1) + 2.  Solución: 3^n - 1.
    Nota: la simulación hace (3^(n+1) - 1) / 2 llamadas, así que también su
    tiempo de ejecución crece como 3^n.
    """
    if n == 0:
        return 0                          # caso base: 0 niveles
    ops = 0
    for _ in range(3):                    # una sincronización por bodega
        ops += r4_sincronizar(n - 1)
    return ops + 2                        # 2 operaciones de confirmación


# ---------------------------------------------------------------------------
# Verificación de cotas
# ---------------------------------------------------------------------------

def verificar_cota(T, g, c1: float, c2: float, n0: int, N: int) -> bool:
    """
    Comprueba c1 * g(n) <= T(n) <= c2 * g(n) para todo n en [n0, N].
    Si alguna n falla, la imprime y devuelve False; si todas cumplen, True.
    """
    for n in range(n0, N + 1):
        tn, gn = T(n), g(n)
        if not (c1 * gn <= tn <= c2 * gn):
            print(f"  Falla en n = {n}: {c1 * gn:.2f} <= {tn} <= {c2 * gn:.2f} es falso")
            return False
    return True


def imprimir_tabla(nombre: str, T, g, etiqueta_g: str, valores: list[int]) -> None:
    """Imprime T(n), g(n) y la razón T(n)/g(n) para algunos n."""
    print(f"\n{nombre}: T(n) frente a g(n) = {etiqueta_g}")
    print(f"{'n':>6} | {'T(n)':>14} | {'g(n)':>14} | {'T(n)/g(n)':>10}")
    print("-" * 54)
    for n in valores:
        tn, gn = T(n), g(n)
        print(f"{n:>6} | {tn:>14,} | {gn:>14,.1f} | {tn / gn:>10.4f}")


def primer_n_supera(T, factor: int) -> int:
    """Devuelve el menor entero n >= 1 tal que T(n) > factor * n."""
    n = 1
    while T(n) <= factor * n:
        n += 1
    return n


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------

def main() -> None:
    print("=== PARTE 6: ESCALABILIDAD DE LOS PROCESOS (COTAS O, OMEGA, THETA) ===")

    potencias = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    imprimir_tabla("R1 Auditoría", r1_auditoria, lambda n: n ** 2, "n^2", [1, 10, 50, 100, 200])
    imprimir_tabla("R2 Zonificar", r2_zonificar, lambda n: math.log2(n), "log2 n", potencias)
    imprimir_tabla("R3 Consolidar", r3_consolidar, lambda n: n * math.log2(n), "n log2 n", potencias)
    imprimir_tabla("R4 Sincronizar", r4_sincronizar, lambda n: 3 ** n, "3^n", [1, 2, 4, 6, 8, 10, 12])

    print("\nVerificación de las cotas Theta (constantes del informe):")
    pruebas = [
        ("R1 en Theta(n^2)     c1=2,   c2=15, n0=1, N=200 ", r1_auditoria, lambda n: n ** 2, 2, 15, 1, 200),
        ("R2 en Theta(log n)   c1=1,   c2=2,  n0=2, N=1000", r2_zonificar, lambda n: math.log2(n), 1, 2, 2, 1000),
        ("R3 en Theta(n log n) c1=0.5, c2=1.5, n0=2, N=1000", r3_consolidar, lambda n: n * math.log2(n), 0.5, 1.5, 2, 1000),
        ("R4 en Theta(3^n)     c1=0.5, c2=1,  n0=1, N=12  ", r4_sincronizar, lambda n: 3 ** n, 0.5, 1, 1, 12),
    ]
    for texto, T, g, c1, c2, n0, N in pruebas:
        ok = verificar_cota(T, g, c1, c2, n0, N)
        print(f"  {texto}: {'VERIFICADO' if ok else 'FALLÓ'}")

    # Comprobación de las fórmulas cerradas en potencias de 2 y en R4
    ok_r2 = all(r2_zonificar(2 ** k) == k + 1 for k in range(0, 21))
    ok_r3 = all(r3_consolidar(2 ** k) == k * 2 ** k for k in range(0, 21))
    ok_r4 = all(r4_sincronizar(n) == 3 ** n - 1 for n in range(0, 13))
    print("\nFórmulas cerradas:")
    print(f"  R2(2^k) = k + 1     para k = 0..20 : {'SÍ' if ok_r2 else 'NO'}")
    print(f"  R3(2^k) = k * 2^k   para k = 0..20 : {'SÍ' if ok_r3 else 'NO'}")
    print(f"  R4(n)   = 3^n - 1   para n = 0..12 : {'SÍ' if ok_r4 else 'NO'}")

    # Contraejemplo: R1 no es O(n)
    n48 = primer_n_supera(r1_auditoria, 100)
    print(f"\nPrimer n en que R1 supera 100*n: n = {n48} "
          f"(T1({n48}) = {r1_auditoria(n48):,} > {100 * n48:,})")

    # T4(20) por fórmula: simularlo exigiría unos 5 * 10^9 llamadas
    print(f"T4(20) = 3^20 - 1 = {3 ** 20 - 1:,} operaciones")


if __name__ == "__main__":
    main()
