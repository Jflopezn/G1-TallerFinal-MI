================================================================================
UNIVERSIDAD EL BOSQUE · INGENIERÍA DE SISTEMAS (4.º SEMESTRE)
MODELIZACIÓN INFORMACIONAL · TALLER FINAL · GRUPO 1 (9 INTEGRANTES)
CASO BOSQUEEXPRESS: ANALÍTICA DE UNA PLATAFORMA DE DOMICILIOS
================================================================================

1. INTEGRANTES DEL GRUPO 1 Y ROLES POR PARTE
--------------------------------------------------------------------------------
  • Partes 1 y 2 (Recurrencias homogéneas: Rutas y Modelos de carga):
      1. Juan David Polo             -> Definición y modelado matemático (P1 y P2)
      2. Javier Serrano              -> Implementación de código (parte1.py, parte2.py)
      3. Sebastián Castellanos       -> Pruebas y verificación (P1 y P2)

  • Partes 3 y 4 (Recursividad en árboles binarios y Recursión estructural):
      4. Gabriela Valencia           -> Definición e inducción estructural (P3 y P4)
      5. Juan Pablo Gomezcasseres    -> Implementación de código (parte3.py, parte4.py)
      6. Vivian Sofía Sierra         -> Pruebas, trazas y verificación (P3 y P4)

  • Partes 5 y 6 (Complejidad algorítmica y Cotas O, Omega, Theta):
      7. Julián López                -> Definición, conteo T(n) y cotas (P5 y P6)
      8. David Ordaz                 -> Implementación de código (parte5.py, parte6.py)
      9. Andrés Camilo Peraza        -> Pruebas experimentales y verificación (P5 y P6)

2. ESTRUCTURA DEL PAQUETE ENTREGABLE (G1_TallerFinal.zip)
--------------------------------------------------------------------------------
  ├── Informe_Taller_Final_Grupo_1.pdf   -> Informe técnico final integrado con
  │                                         portada, integrantes, matriz de aportes,
  │                                         desarrollo de las 6 partes, explicación
  │                                         del código, recomendación ejecutiva y
  │                                         referencias bibliográficas.
  ├── README.txt                         -> Instrucciones detalladas de ejecución.
  └── codigo/                            -> Archivos Python 3 por cada parte:
      ├── parte1.py                      -> Parte 1: Planes de ruta de reparto
      ├── parte2.py                      -> Parte 2: Reconstruir modelos de carga
      ├── parte3.py                      -> Parte 3: Índice de pedidos en ABB
      ├── parte4.py                      -> Parte 4: Contar formas y llamadas
      ├── parte5.py                      -> Parte 5: Rutinas de asignación y tiempos
      └── parte6.py                      -> Parte 6: Cotas O, Omega, Theta y procesos

3. REQUISITOS Y EJECUCIÓN DE CADA ARCHIVO
--------------------------------------------------------------------------------
Todos los programas están escritos en Python 3 (3.10 o superior) y utilizan
únicamente la biblioteca estándar (`math`, `functools`, `time`, `random`,
`statistics`). No se requiere instalar ninguna librería externa.

Para ejecutar los programas, abra una terminal y ubíquese en la carpeta `codigo/`:

    cd codigo

Nota importante: `parte4.py` importa `CODIGOS` y `construir` desde `parte3.py`,
por lo que debe ejecutarse estando ubicado dentro de la carpeta `codigo/`.

  • Parte 1 (Planes de ruta de reparto):
        python3 parte1.py      (o en Windows: python parte1.py)
    Ejecuta `planes_recursivo(n)`, `planes_iterativo(n)` (con `iterar`) y
    `planes_formula(n)` para n = 0..20, imprime la tabla de comparación, el
    conteo de llamadas recursivas para n = 10, 15 y 20, y la razón a_{n+1}/a_n.

  • Parte 2 (Reconstruir modelos de carga):
        python3 parte2.py      (o en Windows: python parte2.py)
    Ejecuta `reconstruir_cramer([2, 12, 64, 320])`, imprime c1 = 8 y c2 = -16,
    la tabla de `verificar(30)` comparando `iterar` contra `cola_formula` y
    `replicas_formula` para n = 0..30, y las predicciones q_4, q_10 y b_12.

  • Parte 3 (Índice de pedidos en ABB):
        python3 parte3.py      (o en Windows: python parte3.py)
    Construye el ABB con los 12 códigos del enunciado (`Nodo`, `insertar`,
    `construir`), imprime el dibujo del árbol acostado (`dibujar`), la tabla de
    traza en postorden de N, h, H e I (`traza`), los recorridos `preorden`,
    `inorden` y `postorden`, las búsquedas `buscar(t, x)` para x = 37, 66, 50 y
    99, y la comparación con el árbol degenerado cuando los códigos llegan
    ordenados de menor a mayor.

  • Parte 4 (Recursión estructural - Formas y llamadas):
        python3 parte4.py      (o en Windows: python parte4.py)
    Calcula B_0 a B_6 con `formas(n)` (@lru_cache), imprime la tabla comparativa
    frente a `catalan(n)` (`comb(2*n, n) // (n + 1)`) para n = 0..12, y verifica
    sobre el índice de la Parte 3 que `vacios(indice) = 13` (n + 1) y que las
    llamadas a `contar(indice)` son 25 (2n + 1).

  • Parte 5 (Complejidad algorítmica - Rutinas de asignación):
        python3 parte5.py      (o en Windows: python parte5.py)
    Ejecuta `rutina_a_lineal`, `rutina_b_binaria` y `rutina_c_pares_zona` en el
    peor caso para n = 1000, 2000, 4000 y 8000, imprimiendo el conteo teórico,
    el conteo del programa y la mediana de 5 corridas en milisegundos con
    `time.perf_counter()`.

  • Parte 6 (Cotas O, Omega y Theta - Escalabilidad de procesos):
        python3 parte6.py      (o en Windows: python parte6.py)
    Simula los procesos nocturnos `r1_auditoria`, `r2_zonificar`,
    `r3_consolidar` y `r4_sincronizar`, imprime las tablas de T(n) vs g(n) y la
    razón T(n)/g(n), comprueba las 4 cotas Theta con `verificar_cota`, verifica
    las fórmulas cerradas, encuentra el primer n donde R1 supera 100*n (n = 48)
    y reporta T4(20) = 3^20 - 1 = 3,486,784,400 operaciones.

================================================================================
