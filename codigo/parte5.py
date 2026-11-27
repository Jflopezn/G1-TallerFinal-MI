"""
Taller Final - Parte 5: Complejidad algorítmica (Rutinas de asignación)
Grupo 1
"""

import random
import statistics
import time


def rutina_a_lineal(lista: list[int], objetivo: int) -> tuple[int, int]:
    """
    Rutina A: Búsqueda lineal en lista desordenada.
    Operación básica: comparación lista[i] == objetivo.
    Retorna (índice o -1, comparaciones).
    """
    comparaciones = 0
    for i, valor in enumerate(lista):
        comparaciones += 1
        if valor == objetivo:
            return i, comparaciones
    return -1, comparaciones


def rutina_b_binaria(lista_ordenada: list[int], objetivo: int) -> tuple[int, int]:
    """
    Rutina B: Búsqueda binaria en lista ordenada.
    Operación básica: comparación con lista_ordenada[medio].
    Retorna (índice o -1, comparaciones).
    """
    izq, der = 0, len(lista_ordenada) - 1
    comparaciones = 0
    while izq <= der:
        medio = (izq + der) // 2
        comparaciones += 1
        if lista_ordenada[medio] == objetivo:
            return medio, comparaciones
        if lista_ordenada[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1, comparaciones


def rutina_c_pares_zona(zonas: list[int]) -> tuple[int, int]:
    """
    Rutina C: Detecta pares de pedidos en la misma zona comparando cada elemento
    con todos los posteriores.
    Operación básica: comparación zonas[i] == zonas[j].
    Retorna (pares_encontrados, comparaciones).
    """
    n = len(zonas)
    pares = 0
    comparaciones = 0
    for i in range(n - 1):
        zi = zonas[i]
        for j in range(i + 1, n):
            comparaciones += 1
            if zi == zonas[j]:
                pares += 1
    return pares, comparaciones


def medir_mediana_ms(func, *args, repeticiones: int = 5) -> tuple[object, float]:
    """Ejecuta func(*args) repeticiones veces y retorna (resultado, mediana_en_ms)."""
    tiempos = []
    resultado = None
    for _ in range(repeticiones):
        t0 = time.perf_counter()
        resultado = func(*args)
        t1 = time.perf_counter()
        tiempos.append((t1 - t0) * 1000.0)
    return resultado, statistics.median(tiempos)


def main() -> None:
    print("=== PARTE 5: COMPLEJIDAD ALGORÍTMICA Y EXPERIMENTO DE DUPLICACIÓN ===\n")
    random.seed(42)
    tamanos = [1000, 2000, 4000, 8000]

    print(
        f"{'n':>6} | {'Rutina':<12} | {'Teórico (peor)':>14} | "
        f"{'Conteo Prog.':>14} | {'Mediana (ms)':>13}"
    )
    print("-" * 71)

    for n in tamanos:
        # Preparamos entradas idénticas para peor caso (elemento ausente)
        lista_desord = random.sample(range(1, n * 10), n)
        lista_ord = sorted(lista_desord)
        zonas = [random.randint(1, 25) for _ in range(n)]
        # Peor caso: código ausente y MAYOR que todos. Para B esto obliga a
        # descartar siempre la mitad izquierda, quedando con floor(m/2)
        # elementos en cada paso (un valor menor que todos da 1 comparación
        # menos para algunos n, porque la mitad izquierda es la más pequeña).
        objetivo_ausente = max(lista_desord) + 1

        # Rutina A (peor caso)
        (_, comp_a), t_a = medir_mediana_ms(rutina_a_lineal, lista_desord, objetivo_ausente)
        teo_a = n
        print(f"{n:>6} | {'A (Lineal)':<12} | {teo_a:>14,} | {comp_a:>14,} | {t_a:>13.4f}")

        # Rutina B (peor caso)
        (_, comp_b), t_b = medir_mediana_ms(rutina_b_binaria, lista_ord, objetivo_ausente)
        teo_b = n.bit_length()  # floor(log2(n)) + 1
        print(f"{n:>6} | {'B (Binaria)':<12} | {teo_b:>14,} | {comp_b:>14,} | {t_b:>13.4f}")

        # Rutina C (todos los pares)
        (_, comp_c), t_c = medir_mediana_ms(rutina_c_pares_zona, zonas)
        teo_c = n * (n - 1) // 2
        print(f"{n:>6} | {'C (Pares)':<12} | {teo_c:>14,} | {comp_c:>14,} | {t_c:>13.4f}")
        print("-" * 71)


if __name__ == "__main__":
    main()
