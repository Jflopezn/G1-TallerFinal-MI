# Parte 1: Planes de ruta de reparto (BosqueExpress)

llamadas = 0


def planes_recursivo(n):
    # Casos base: 0 cuadras = 1 plan vacio, 1 cuadra = 2 modos
    global llamadas
    llamadas += 1
    if n == 0:
        return 1
    if n == 1:
        return 2
    return 2 * planes_recursivo(n - 1) + 3 * planes_recursivo(n - 2)


def contar_llamadas(n):
    global llamadas
    llamadas = 0
    return planes_recursivo(n), llamadas


def iterar(coefs, iniciales, n):
    if n < len(iniciales):
        return iniciales[n]
    ventana = list(iniciales)
    for _ in range(len(iniciales), n + 1):
        siguiente = sum(c * v for c, v in zip(coefs, reversed(ventana)))
        ventana.pop(0)
        ventana.append(siguiente)
    return ventana[-1]


def planes_iterativo(n):
    return iterar([2, 3], [1, 2], n)


def planes_formula(n):
    return (3 ** (n + 1) + (-1) ** n) // 4


def main():
    print(f"{'n':>3} | {'Recursivo':>12} | {'Iterativo':>12} | {'Formula':>12} | {'Coinciden':>9} | {'Llamadas':>10}")
    print("-" * 72)

    reporte = {}
    for n in range(21):
        rec, cnt = contar_llamadas(n)
        ite = planes_iterativo(n)
        for_ = planes_formula(n)
        ok = rec == ite == for_
        print(f"{n:>3} | {rec:>12} | {ite:>12} | {for_:>12} | {str(ok):>9} | {cnt:>10}")
        if n in (10, 15, 20):
            reporte[n] = (for_, cnt)

    print("\nLlamadas recursivas:")
    for n, (val, cnt) in reporte.items():
        print(f"n={n}: a_{n}={val}, llamadas={cnt}")

    print("\nRazon a_(n+1) / a_n:")
    for n in (5, 10, 15, 19):
        print(f"a_{n+1}/a_{n} = {planes_formula(n + 1) / planes_formula(n):.8f}")


if __name__ == "__main__":
    main()
