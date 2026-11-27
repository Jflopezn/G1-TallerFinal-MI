# -*- coding: utf-8 -*-
"""
=====================================================================
 PARTE 3 - Recursividad en árboles binarios - Índice de pedidos
 Taller final · Modelización Informacional · Grupo 1 · BosqueExpress
=====================================================================

¿Qué hace este programa?
    1. Construye un Árbol Binario de Búsqueda (ABB) con los códigos de
       pedido del día, insertándolos en el orden en que llegan.
    2. Calcula con funciones RECURSIVAS:
         N(T) -> número de nodos
         h(T) -> altura (en aristas)
         H(T) -> número de hojas
         I(T) -> número de nodos internos
    3. Imprime los tres recorridos: preorden, inorden y postorden.
    4. Busca algunos códigos y cuenta cuántas comparaciones hizo.
    5. Muestra qué pasa si los códigos llegan ordenados (árbol "en fila").

¿Cómo se ejecuta?
    python3 parte3.py

Idea general de TODAS las funciones recursivas de este archivo:
    - Un árbol es o bien VACÍO (ø, en Python: None),
      o bien una raíz r con un subárbol izquierdo L y uno derecho R.
    - Por eso cada función tiene:
        * un CASO BASE  -> qué responder si el árbol está vacío (None)
        * un PASO       -> cómo armar la respuesta usando lo que
                           devuelven L y R (la función se llama a sí misma).

Solo usa la biblioteca estándar de Python 3 (no hay que instalar nada).
"""

# Códigos de pedido en el orden en que llegan (dato del enunciado).
CODIGOS = [50, 30, 72, 18, 41, 60, 85, 35, 47, 66, 93, 37]


# =====================================================================
#  CLASE NODO
# =====================================================================
class Nodo:
    """Representa UN nodo del árbol, es decir, la tripleta (r, L, R).

    Atributos:
        clave -> el código de pedido guardado en el nodo (la raíz r).
        izq   -> el subárbol izquierdo L (otro Nodo, o None si está vacío).
        der   -> el subárbol derecho R  (otro Nodo, o None si está vacío).

    El árbol vacío ø NO es un objeto Nodo: se representa con None.
    """

    def __init__(self, clave):
        # Cuando se crea un nodo nuevo, todavía no tiene hijos:
        # es exactamente (x, ø, ø).
        self.clave = clave
        self.izq = None   # subárbol L vacío
        self.der = None   # subárbol R vacío


# =====================================================================
#  INSERTAR  (construcción del ABB)
# =====================================================================
def insertar(t, x):
    """Inserta el código x en el ABB t y devuelve el árbol resultante.

    Definición recursiva:
        Caso base:  insertar(ø, x) = (x, ø, ø)
                    -> si el árbol está vacío, x se vuelve un nodo nuevo.
        Paso:       si x < r -> (r, insertar(L, x), R)   va a la izquierda
                    si x > r -> (r, L, insertar(R, x))   va a la derecha
                    si x = r -> (r, L, R)                ya estaba, no se repite

    Regla del ABB: lo menor a la izquierda, lo mayor a la derecha.
    """
    # CASO BASE: llegamos a un espacio vacío -> aquí se crea el nodo.
    if t is None:
        return Nodo(x)

    # PASO: comparamos x con la raíz y bajamos SOLO por un lado.
    if x < t.clave:
        # x es menor: se inserta dentro del subárbol izquierdo.
        # Guardamos lo que devuelve la llamada porque, si L estaba vacío,
        # la llamada devuelve el nodo nuevo y hay que "colgarlo" aquí.
        t.izq = insertar(t.izq, x)
    elif x > t.clave:
        # x es mayor: se inserta dentro del subárbol derecho.
        t.der = insertar(t.der, x)
    # Si x == t.clave no hacemos nada (no se permiten códigos repetidos).

    # Devolvemos la misma raíz: el árbol sigue empezando en el mismo nodo.
    return t


def construir(lista):
    """Construye un ABB insertando los códigos de 'lista' uno por uno,
    en el mismo orden en que aparecen (como llegan los pedidos)."""
    t = None                 # se empieza con el árbol vacío ø
    for x in lista:
        t = insertar(t, x)   # cada inserción devuelve el árbol actualizado
    return t


# =====================================================================
#  FUNCIONES N, h, H, I
# =====================================================================
def contar(t):
    """N(T): número de nodos del árbol.

        N(ø) = 0
        N(T) = 1 + N(L) + N(R)

    Se cuenta la raíz (el 1) más todo lo que haya a cada lado.
    """
    if t is None:            # caso base: un árbol vacío no tiene nodos
        return 0
    return 1 + contar(t.izq) + contar(t.der)   # paso recursivo


def altura(t):
    """h(T): altura del árbol medida en ARISTAS (las líneas que unen nodos),
    o sea, la longitud del camino más largo desde la raíz hasta una hoja.

        h(ø) = -1
        h(T) = 1 + max(h(L), h(R))

    ¿Por qué h(ø) = -1? Para que una hoja dé 1 + max(-1, -1) = 0:
    una hoja sola no tiene ninguna arista hacia abajo.
    """
    if t is None:            # caso base
        return -1
    # paso: 1 arista para bajar + la altura del lado más profundo
    return 1 + max(altura(t.izq), altura(t.der))


def hojas(t):
    """H(T): número de hojas (nodos que NO tienen hijos).

        H(ø)    = 0
        H(hoja) = 1
        H(T)    = H(L) + H(R)
    """
    if t is None:                              # caso base 1: árbol vacío
        return 0
    if t.izq is None and t.der is None:        # caso base 2: es una hoja
        return 1
    # paso: la raíz no es hoja, así que solo se suman las hojas de abajo
    return hojas(t.izq) + hojas(t.der)


def internos(t):
    """I(T): número de nodos internos (los que tienen al menos un hijo).

        I(T) = N(T) - H(T)

    Todo nodo es hoja o es interno, así que los internos son
    'todos los nodos menos las hojas'.
    """
    return contar(t) - hojas(t)


# =====================================================================
#  RECORRIDOS
#  Los tres recorren TODO el árbol; solo cambia en qué momento
#  se anota la raíz. Cada uno devuelve una lista de Python.
# =====================================================================
def preorden(t):
    """Preorden = r, L, R  (primero la raíz, luego izquierda, luego derecha)."""
    if t is None:            # caso base: árbol vacío -> lista vacía
        return []
    return [t.clave] + preorden(t.izq) + preorden(t.der)


def inorden(t):
    """Inorden = L, r, R  (izquierda, raíz, derecha).
    En un ABB este recorrido sale ORDENADO de menor a mayor, porque todo lo
    de L es menor que r y todo lo de R es mayor que r."""
    if t is None:
        return []
    return inorden(t.izq) + [t.clave] + inorden(t.der)


def postorden(t):
    """Postorden = L, R, r  (izquierda, derecha y la raíz al final)."""
    if t is None:
        return []
    return postorden(t.izq) + postorden(t.der) + [t.clave]


# =====================================================================
#  BUSCAR
# =====================================================================
def buscar(t, x):
    """Busca el código x en el ABB t.
    Devuelve una pareja (encontrado, comparaciones):
        encontrado    -> True si x está en el árbol, False si no.
        comparaciones -> cuántos nodos se compararon con x.

    Caso base 1: árbol vacío -> x no está; no se compara nada más (0).
    Caso base 2: x == r      -> lo encontramos con 1 comparación.
    Paso:        se compara x con r (1 comparación) y se baja SOLO
                 al lado donde podría estar x (izquierda si es menor,
                 derecha si es mayor). Al resultado de abajo se le suma 1.
    """
    if t is None:                       # caso base 1
        return False, 0
    if x == t.clave:                    # caso base 2
        return True, 1
    if x < t.clave:                     # paso: buscar a la izquierda
        encontrado, c = buscar(t.izq, x)
    else:                               # paso: buscar a la derecha
        encontrado, c = buscar(t.der, x)
    return encontrado, 1 + c            # +1 por la comparación con esta raíz


# =====================================================================
#  UTILIDADES PARA MOSTRAR RESULTADOS (no son parte del modelo)
# =====================================================================
def dibujar(t, prefijo="", es_izq=None):
    """Dibuja el árbol "acostado": la raíz queda a la izquierda,
    los hijos derechos arriba y los hijos izquierdos abajo.
    Gira la cabeza a la izquierda para verlo como un árbol normal.

    Usa recursión: primero dibuja el lado derecho, luego el nodo,
    luego el lado izquierdo. 'prefijo' guarda las líneas verticales
    que hay que repetir para que las ramas queden alineadas."""
    if t is None:
        return
    dibujar(t.der, prefijo + ("│   " if es_izq else "    "), False)
    conector = "" if es_izq is None else ("└── " if es_izq else "┌── ")
    print(prefijo + conector + str(t.clave))
    dibujar(t.izq, prefijo + ("    " if es_izq or es_izq is None else "│   "), True)


def traza(t):
    """Imprime una fila con N, h, H, I por cada subárbol.
    Recorre en POSTORDEN (hijos antes que el padre) porque es el orden en
    que la recursión realmente calcula los valores: un nodo solo puede
    calcular su N, h o H cuando ya conoce los de sus hijos."""
    if t is None:
        return
    traza(t.izq)
    traza(t.der)
    hi = t.izq.clave if t.izq else "ø"   # raíz del subárbol izquierdo (o ø)
    hd = t.der.clave if t.der else "ø"   # raíz del subárbol derecho (o ø)
    print(f"{t.clave:>5} | {str(hi):>4} | {str(hd):>4} | {contar(t):>3} | "
          f"{altura(t):>3} | {hojas(t):>3} | {internos(t):>3}")


# =====================================================================
#  PROGRAMA PRINCIPAL
#  Solo se ejecuta si se corre "python3 parte3.py" directamente.
#  Si otro archivo hace "import parte3" (como parte4.py), este bloque
#  NO se ejecuta; solo se cargan las funciones.
# =====================================================================
if __name__ == "__main__":
    # Construimos el índice con los códigos en el orden de llegada.
    indice = construir(CODIGOS)

    # ---- a) Dibujo del árbol
    print("=== a) ABB con los códigos", CODIGOS, "===")
    print("(árbol acostado: la raíz a la izquierda, el lado derecho arriba)")
    dibujar(indice)

    # ---- b) Traza de N, h, H, I
    print("\n=== b) Traza de N, h, H, I por subárbol (de las hojas a la raíz) ===")
    print(" raíz |  L   |  R   |  N  |  h  |  H  |  I")
    print("-" * 44)
    traza(indice)
    print(f"\nÍndice completo: N = {contar(indice)}, h = {altura(indice)}, "
          f"H = {hojas(indice)}, I = {internos(indice)}")

    # ---- c) Recorridos
    print("\n=== c) Recorridos ===")
    print("Preorden :", preorden(indice))
    print("Inorden  :", inorden(indice))
    print("Postorden:", postorden(indice))
    # Comprobación: el inorden debe ser igual a la lista ordenada.
    print("¿Inorden ordenado?", inorden(indice) == sorted(CODIGOS))

    # ---- d) Búsquedas pedidas en el enunciado
    print("\n=== d) Búsquedas ===")
    for x in [37, 66, 50, 99]:
        encontrado, comp = buscar(indice, x)
        print(f"buscar({x:>2}) -> encontrado = {str(encontrado):<5}  "
              f"comparaciones = {comp}")

    # ---- e) Mismos códigos pero llegando ordenados
    print("\n=== e) Si los códigos llegan ordenados de menor a mayor ===")
    ordenados = sorted(CODIGOS)
    degenerado = construir(ordenados)     # queda un árbol "en fila"
    print("Orden de llegada:", ordenados)
    print(f"Altura árbol degenerado = {altura(degenerado)}  "
          f"(árbol original: {altura(indice)})")
    # Peor caso = la búsqueda que más comparaciones necesita.
    # Se prueban todos los códigos y uno que no existe (99).
    peor_deg = max(buscar(degenerado, x)[1] for x in ordenados + [99])
    peor_ori = max(buscar(indice, x)[1] for x in CODIGOS + [99])
    print(f"Peor caso de comparaciones: degenerado = {peor_deg}, "
          f"original = {peor_ori}")
