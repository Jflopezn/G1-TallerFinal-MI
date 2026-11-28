# Parte 2: Reconstruir modelos de carga (BosqueExpress)


def iterar(coefs, iniciales, n):
    if n < len(iniciales):
        return iniciales[n]
    ventana = list(iniciales)
    for _ in range(len(iniciales), n + 1):
        siguiente = sum(c * v for c, v in zip(coefs, reversed(ventana)))
        ventana.pop(0)
        ventana.append(siguiente)
    return ventana[-1]


def reconstruir_cramer(datos):
    # Sistema 2x2 para q_n = c1*q_(n-1) + c2*q_(n-2)
    q0, q1, q2, q3 = datos
    det = q1 * q1 - q0 * q2
    if det == 0:
        raise ValueError("Determinante igual a 0, no hay solucion unica.")
    c1 = (q2 * q1 - q0 * q3) // det
    c2 = (q1 * q3 - q2 * q2) // det
    return c1, c2


def cola_formula(n):
    return (2 + n) * (4 ** n)


def replicas_formula(n):
    return (2 ** n) + 1 + ((-1) ** n)


def verificar(n_max=30):
    datos_cola = [2, 12, 64, 320]
    c1, c2 = reconstruir_cramer(datos_cola)
    print(f"Cramer: c1={c1}, c2={c2}")

    print(f"{'n':>3} | {'q_n iter':>22} | {'q_n form':>22} | {'OK q':>5} | {'b_n iter':>12} | {'b_n form':>12} | {'OK b':>5}")
    print("-" * 96)

    todo_ok = True
    for n in range(n_max + 1):
        q_it = iterar([c1, c2], [2, 12], n)
        q_fo = cola_formula(n)
        b_it = iterar([2, 1, -2], [3, 2, 6], n)
        b_fo = replicas_formula(n)
        ok_q = q_it == q_fo
        ok_b = b_it == b_fo
        todo_ok = todo_ok and ok_q and ok_b
        print(f"{n:>3} | {q_it:>22} | {q_fo:>22} | {str(ok_q):>5} | {b_it:>12} | {b_fo:>12} | {str(ok_b):>5}")
    return todo_ok


def main():
    todo_ok = verificar(30)
    print(f"\nq_4  = {cola_formula(4)}")
    print(f"q_10 = {cola_formula(10)}")
    print(f"b_12 = {replicas_formula(12)}")
    print(f"Todo coincide (n <= 30): {todo_ok}")


if __name__ == "__main__":
    main()
