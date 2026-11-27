# -*- coding: utf-8 -*-
"""
=====================================================================
 PARTE 4 - Recursión estructural - Contar formas y llamadas
 Taller final · Modelización Informacional · Grupo 1 · BosqueExpress
=====================================================================

¿Qué hace este programa?
    1. formas(n): calcula B_n, cuántos árboles binarios DISTINTOS
       (por su forma, sin importar los números) hay con n nodos.
       Usa memorización para no repetir cálculos.
    2. Compara formas(n) con la fórmula cerrada de Catalan
       comb(2n, n) // (n + 1) para n = 0, ..., 12.
    3. vacios(t): cuenta los subárboles vacíos (ø) de un árbol.
    4. contar(t): cuenta nodos (igual que en la Parte 3) pero además
       lleva un CONTADOR GLOBAL de cuántas veces fue llamada.
    5. Aplica vacios y contar al índice de pedidos de la Parte 3 y
       compara con la teoría: n + 1 vacíos y 2n + 1 llamadas.

¿Cómo se ejecuta?
    python3 parte4.py
    (parte3.py debe estar en la MISMA carpeta, porque de ahí se toma
     el árbol de pedidos)

Solo usa la biblioteca estándar de Python 3.
"""

# lru_cache: "decorador" que guarda los resultados ya calculados de una
#            función. Si se vuelve a pedir el mismo valor, lo devuelve
#            de memoria en vez de recalcularlo (memorización).
from functools import lru_cache

# comb(a, b): coeficiente binomial "a en b" = a! / (b! (a-b)!)
from math import comb

# Reutilizamos de la Parte 3 la lista de códigos y la función que arma el ABB.
from parte3 import CODIGOS, construir


# =====================================================================
#  formas(n)  ->  B_n
# =====================================================================
@lru_cache(maxsize=None)   # maxsize=None: guarda TODOS los resultados
def formas(n):
    """Número de árboles binarios distintos (por su forma) con n nodos.

        B_0 = 1                                   (solo el árbol vacío)
        B_n = suma desde i=0 hasta n-1 de  B_i * B_(n-1-i)

    Razonamiento ("conteo por la raíz"):
        - La raíz usa 1 nodo, quedan n - 1 nodos.
        - i nodos van al subárbol izquierdo y n - 1 - i al derecho.
        - Izquierda y derecha se eligen de forma independiente
          -> se MULTIPLICAN (principio del producto).
        - Cada valor de i es un caso distinto que no se repite
          -> se SUMAN (principio de la suma).

    Sin memorización, formas(n) recalcularía muchísimas veces los mismos
    B_k y sería muy lento. Con @lru_cache cada B_k se calcula una vez.
    """
    if n == 0:                          # caso base
        return 1
    total = 0
    for i in range(n):                  # i = 0, 1, ..., n-1 (nodos a la izquierda)
        total += formas(i) * formas(n - 1 - i)
    return total


def catalan(n):
    """Fórmula cerrada de los números de Catalan: C(2n, n) / (n + 1).
    Se usa // (división entera) porque el resultado siempre es entero
    y así se evitan decimales."""
    return comb(2 * n, n) // (n + 1)


# =====================================================================
#  vacios(t)
# =====================================================================
def vacios(t):
    """Cuenta los subárboles vacíos (ø) de un árbol: los "huecos" donde
    podría colgarse un nodo nuevo.

        V(ø) = 1               (un árbol vacío ES un subárbol vacío)
        V(T) = V(L) + V(R)     (la raíz no es vacía; se suman los de abajo)

    Teorema (demostrado por inducción estructural en el informe):
        V(T) = N(T) + 1
    """
    if t is None:                       # caso base
        return 1
    return vacios(t.izq) + vacios(t.der)  # paso


# =====================================================================
#  contar(t) con contador de llamadas
# =====================================================================
# Variable GLOBAL: vive fuera de la función, así que su valor se conserva
# entre una llamada y otra. Cada vez que contar() se ejecuta le suma 1.
llamadas = 0


def contar(t):
    """N(T): número de nodos, igual que en la Parte 3:
        N(ø) = 0 ;  N(T) = 1 + N(L) + N(R)

    Además suma 1 a la variable global 'llamadas' cada vez que se ejecuta,
    INCLUIDAS las llamadas sobre árboles vacíos (son las que detienen la
    recursión). Por eso el total es (n nodos) + (n + 1 vacíos) = 2n + 1.
    """
    global llamadas          # indica que vamos a modificar la variable global
    llamadas += 1            # se cuenta esta llamada
    if t is None:            # caso base
        return 0
    return 1 + contar(t.izq) + contar(t.der)   # paso


# =====================================================================
#  PROGRAMA PRINCIPAL
# =====================================================================
if __name__ == "__main__":
    # ---- a) Primeros valores de B_n
    print("=== a) B_0 a B_6 con la recurrencia ===")
    for n in range(7):
        print(f"B_{n} = {formas(n)}")

    # ---- c) Comparación con la fórmula de Catalan
    print("\n=== c) formas(n) vs comb(2n, n)//(n+1) para n <= 12 ===")
    print(" n |  formas(n) |  Catalan  | ¿coinciden?")
    print("-" * 42)
    for n in range(13):
        print(f"{n:>2} | {formas(n):>10} | {catalan(n):>9} | "
              f"{formas(n) == catalan(n)}")

    # ---- b) y c) vacíos y llamadas sobre el índice de la Parte 3
    print("\n=== b) y c) vacíos y llamadas sobre el índice de la Parte 3 ===")
    indice = construir(CODIGOS)     # mismo árbol de 12 pedidos
    llamadas = 0                    # reiniciamos el contador antes de medir
    n = contar(indice)              # esta llamada hace subir 'llamadas'
    print(f"Nodos n              = {n}")
    print(f"Subárboles vacíos    = {vacios(indice)}   (teoría: n + 1 = {n + 1})")
    print(f"Llamadas a contar(t) = {llamadas}   (teoría: 2n + 1 = {2 * n + 1})")
